# Copyright 2026 Vikingo Software
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import logging

from .models.afipws_connection import OLD_SERVICE

_logger = logging.getLogger(__name__)


def post_init_hook(env):
    """Borra las conexiones guardadas del servicio deprecado.

    Sus tickets fueron pedidos para ws_sr_padron_a5, que ARCA ya no autoriza.
    """
    connections = env["afipws.connection"].search([("afip_ws", "=", OLD_SERVICE)])
    _logger.info("Se borran %s conexiones de %s", len(connections), OLD_SERVICE)
    connections.unlink()
