# Copyright 2026 Vikingo Software
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from types import SimpleNamespace
from unittest.mock import patch

from odoo import fields
from odoo.tests import TransactionCase, tagged

from ..hooks import post_init_hook
from ..models.fiscal_ws_mapping import OLD_SERVICE, SERVICE

PROD_URL = "https://aws.arca.gob.ar/sr-padron/webservices/personaServiceA5?wsdl"
HOMO_URL = "https://awshomo.afip.gov.ar/sr-padron/webservices/personaServiceA5?wsdl"


def census_response():
    """Respuesta de getPersona_v2 con lo mínimo que lee l10n_ar_fiscal_ws."""
    return SimpleNamespace(
        datosGenerales=SimpleNamespace(
            razonSocial="VIKINGO SOFTWARE SA",
            apellido=None,
            nombre=None,
            domicilioFiscal=SimpleNamespace(
                direccion="AV SIEMPRE VIVA 742",
                localidad="CORDOBA",
                codPostal="5000",
                descripcionProvincia="CORDOBA",
            ),
        ),
        datosMonotributo=None,
        datosRegimenGeneral=SimpleNamespace(
            impuesto=[SimpleNamespace(idImpuesto=30, estadoImpuesto="ACTIVO")]
        ),
    )


@tagged("post_install", "-at_install")
class TestConstancia(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.FiscalWs = cls.env["l10n_ar.fiscal.ws"]
        cls.Mapping = cls.env["l10n_ar.fiscal.ws.mapping"]
        cls.Connection = cls.env["l10n_ar.fiscal.ws.connection"]
        cls.service = cls.env.ref(
            "l10n_ar_afipws_constancia.fiscal_ws_constancia_inscripcion"
        )
        cls.partner = cls.env["res.partner"].create(
            {
                "name": "Contacto a actualizar",
                "l10n_latam_identification_type_id": cls.env.ref("l10n_ar.it_cuit").id,
                "vat": "30714295698",
            }
        )

    def _ticket(self, fiscal_ws):
        now = fields.Datetime.now()
        return self.Connection.create(
            {
                "company_id": self.company.id,
                "fiscal_ws_id": fiscal_ws.id,
                "type": "production",
                "token": "token",
                "sign": "sign",
                "generation_time": now,
                "expiration_time": fields.Datetime.add(now, hours=12),
            }
        )

    def test_urls(self):
        self.assertEqual(self.FiscalWs._get_url(SERVICE, "production"), PROD_URL)
        self.assertEqual(self.FiscalWs._get_url(SERVICE, "homologation"), HOMO_URL)
        self.assertTrue(self.service.has_dummy)

    def test_old_service_redirected(self):
        mapping = self.Mapping._get_mapping(OLD_SERVICE, "person")
        self.assertEqual(mapping.fiscal_ws_id, self.service)
        self.assertEqual(mapping.method_name, "getPersona_v2")
        self.assertEqual(mapping.build(self.partner), {"idPersona": 30714295698})

    def test_census_uses_new_service(self):
        """La consulta de padrón pide el ticket y llama al servicio nuevo."""
        ticket = self._ticket(self.service)
        company_cls = self.env.registry["res.company"]
        connection_cls = self.env.registry["l10n_ar.fiscal.ws.connection"]
        with (
            patch.object(
                company_cls, "_get_fiscal_ws_connection", return_value=ticket
            ) as get_connection,
            patch.object(
                connection_cls, "_auth_payload", return_value={"token": "token"}
            ),
            patch.object(
                connection_cls, "call", return_value=(census_response(), {})
            ) as call,
        ):
            values = self.partner.l10n_ar_get_data_from_census()
        get_connection.assert_called_once_with(SERVICE)
        method, payload = call.call_args.args
        self.assertEqual(method, "getPersona_v2")
        self.assertEqual(payload, {"token": "token", "idPersona": 30714295698})
        self.assertEqual(values["name"], "VIKINGO SOFTWARE SA")
        self.assertEqual(
            values["l10n_ar_afip_responsibility_type_id"],
            self.env.ref("l10n_ar.res_IVARI").id,
        )

    def test_post_init_hook(self):
        old_ws = self.env.ref("l10n_ar_fiscal_ws.fiscal_ws_padron_a5")
        old = self._ticket(old_ws)
        new = self._ticket(self.service)
        post_init_hook(self.env)
        self.assertFalse(old.exists())
        self.assertTrue(new.exists())
