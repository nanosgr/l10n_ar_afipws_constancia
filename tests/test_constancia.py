# Copyright 2026 Vikingo Software
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from unittest.mock import patch

from odoo.tests import TransactionCase, tagged

from ..hooks import post_init_hook
from ..models.afipws_connection import OLD_SERVICE, SERVICE

FAKE_AUTH = {
    "uniqueid": "1",
    "generationtime": "2026-10-31T10:00:00-03:00",
    "expirationtime": "2099-12-31T10:00:00-03:00",
    "token": "token",
    "sign": "sign",
}


@tagged("post_install", "-at_install")
class TestConstancia(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.Connection = cls.env["afipws.connection"]
        cls.env["ir.config_parameter"].sudo().set_param(
            "afip.ws.env.type", "production"
        )

    def test_urls(self):
        self.assertEqual(
            self.Connection.get_afip_ws_url(SERVICE, "production"),
            "https://aws.arca.gob.ar/sr-padron/webservices/personaServiceA5?wsdl",
        )
        self.assertEqual(
            self.Connection.get_afip_ws_url(SERVICE, "homologation"),
            "https://awshomo.arca.gob.ar/sr-padron/webservices/personaServiceA5?wsdl",
        )

    def test_ws_class(self):
        from pyafipws.ws_sr_padron import WSSrPadronA5

        ws = self.Connection._get_ws(SERVICE)
        self.assertIsInstance(ws, WSSrPadronA5)
        self.assertFalse(ws.HOMO)

    def test_old_service_redirected(self):
        company_cls = self.env.registry["res.company"]
        with (
            patch.object(
                company_cls,
                "get_key_and_certificate",
                return_value=("pkey", "cert"),
            ),
            patch.object(
                company_cls, "authenticate", return_value=dict(FAKE_AUTH)
            ) as authenticate,
        ):
            connection = self.company.get_connection(OLD_SERVICE)
        self.assertEqual(connection.afip_ws, SERVICE)
        self.assertEqual(authenticate.call_args.args[0], SERVICE)

    def test_post_init_hook(self):
        old = self.Connection.create(
            {
                "company_id": self.company.id,
                "type": "production",
                "afip_ws": OLD_SERVICE,
            }
        )
        new = self.Connection.create(
            {"company_id": self.company.id, "type": "production", "afip_ws": SERVICE}
        )
        post_init_hook(self.env)
        self.assertFalse(old.exists())
        self.assertTrue(new.exists())
