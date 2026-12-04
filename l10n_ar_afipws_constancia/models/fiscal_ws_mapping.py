# Copyright 2026 Vikingo Software
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import api, models

OLD_SERVICE = "ws_sr_padron_a5"
SERVICE = "ws_sr_constancia_inscripcion"


class L10nArFiscalWsMapping(models.Model):
    _inherit = "l10n_ar.fiscal.ws.mapping"

    @api.model
    def _get_mapping(self, ws_code, code):
        # l10n_ar_fiscal_ws 19.0 pide el servicio deprecado ws_sr_padron_a5
        # (res.partner.l10n_ar_get_data_from_census). Se redirige al reemplazo,
        # que tiene los mismos métodos: el ticket de acceso se pide con el code
        # del servicio, así que también sale para ws_sr_constancia_inscripcion.
        if ws_code == OLD_SERVICE:
            ws_code = SERVICE
        return super()._get_mapping(ws_code, code)
