ARCA dio de baja el servicio de padrón `ws_sr_padron_a5` y lo reemplazó por
`ws_sr_constancia_inscripcion`, que usa el mismo endpoint (`personaServiceA5`) y
devuelve los mismos datos.

`l10n_ar_afipws` 18.0 de ingadhoc sigue pidiendo el ticket de acceso para
`ws_sr_padron_a5`, por lo que ARCA responde
`coe.notAuthorized: Computador no autorizado a acceder al servicio`.

Este módulo adapta la corrección que ingadhoc hizo en 17.0
([PR #93](https://github.com/ingadhoc/odoo-argentina-ce/pull/93)):

- Agrega el servicio `ws_sr_constancia_inscripcion` a las conexiones, con las URLs de
  `arca.gob.ar`.
- Redirige los pedidos de conexión a `ws_sr_padron_a5` hacia el servicio nuevo.
- Cambia el texto del botón del contacto de "AFIP A5" a "ARCA Constancia".
- Al instalarse, borra las conexiones guardadas de `ws_sr_padron_a5`.
