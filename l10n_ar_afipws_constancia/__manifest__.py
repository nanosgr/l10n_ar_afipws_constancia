# Copyright 2026 Vikingo Software
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Argentina - Padrón ARCA: Constancia de Inscripción",
    "summary": "Consulta el padrón con ws_sr_constancia_inscripcion en lugar del "
    "servicio deprecado ws_sr_padron_a5",
    "version": "19.0.1.0.0",
    "category": "Localization/Argentina",
    "website": "https://gestion.vikingosoftware.com",
    "author": "Vikingo Software",
    "license": "AGPL-3",
    "depends": ["l10n_ar_fiscal_ws"],
    "data": ["data/fiscal_ws.xml", "views/res_partner.xml"],
    "post_init_hook": "post_init_hook",
    "installable": True,
    "auto_install": False,
    "application": False,
}
