# Copyright 2026 Vikingo Software
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import models

from .afipws_connection import OLD_SERVICE, SERVICE


class ResCompany(models.Model):
    _inherit = "res.company"

    def get_connection(self, afip_ws):
        # l10n_ar_afipws 18.0 pide el servicio deprecado ws_sr_padron_a5
        # (res_partner.get_data_from_padron_afip). Se redirige al reemplazo.
        if afip_ws == OLD_SERVICE:
            afip_ws = SERVICE
        return super().get_connection(afip_ws)
