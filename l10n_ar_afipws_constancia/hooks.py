# Copyright 2026 Vikingo Software
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import logging

from .models.fiscal_ws_mapping import OLD_SERVICE

_logger = logging.getLogger(__name__)


def post_init_hook(env):
    """Borra los tickets de acceso guardados del servicio deprecado.

    Fueron pedidos para ws_sr_padron_a5, que ARCA ya no autoriza.
    """
    connections = env["l10n_ar.fiscal.ws.connection"].search(
        [("fiscal_ws_id.code", "=", OLD_SERVICE)]
    )
    _logger.info("Se borran %s tickets de %s", len(connections), OLD_SERVICE)
    connections.unlink()
