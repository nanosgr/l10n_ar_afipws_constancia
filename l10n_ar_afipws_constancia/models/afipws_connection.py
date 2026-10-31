# Copyright 2026 Vikingo Software
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import api, fields, models

OLD_SERVICE = "ws_sr_padron_a5"
SERVICE = "ws_sr_constancia_inscripcion"
SERVICE_URLS = {
    "production": "https://aws.arca.gob.ar/sr-padron/webservices/personaServiceA5?wsdl",
    "homologation": (
        "https://awshomo.arca.gob.ar/sr-padron/webservices/personaServiceA5?wsdl"
    ),
}


class AfipwsConnection(models.Model):
    _inherit = "afipws.connection"

    afip_ws = fields.Selection(
        selection_add=[(SERVICE, "Constancia de Inscripción")],
        ondelete={SERVICE: "cascade"},
    )

    @api.model
    def get_afip_ws_url(self, afip_ws, environment_type):
        if afip_ws == SERVICE:
            return SERVICE_URLS.get(environment_type, SERVICE_URLS["homologation"])
        return super().get_afip_ws_url(afip_ws, environment_type)

    @api.model
    def _get_ws(self, afip_ws):
        if afip_ws == SERVICE:
            from pyafipws.ws_sr_padron import WSSrPadronA5

            ws = WSSrPadronA5()
            # Mismo arreglo que connect() aplica a ws_sr_padron_a4/a5
            ws.HOMO = False
            return ws
        return super()._get_ws(afip_ws)
