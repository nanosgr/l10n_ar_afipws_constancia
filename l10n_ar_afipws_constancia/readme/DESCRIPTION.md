ARCA dio de baja el servicio de padrón `ws_sr_padron_a5` y lo reemplazó por
`ws_sr_constancia_inscripcion`, que usa el mismo endpoint (`personaServiceA5`) y
devuelve los mismos datos.

`l10n_ar_fiscal_ws` 19.0 de ingadhoc sigue pidiendo el ticket de acceso para
`ws_sr_padron_a5`, por lo que ARCA responde
`coe.notAuthorized: Computador no autorizado a acceder al servicio`.

Este módulo adapta la corrección que ingadhoc hizo en 17.0
([PR #93](https://github.com/ingadhoc/odoo-argentina-ce/pull/93)):

- Agrega el servicio fiscal `ws_sr_constancia_inscripcion`
  (*Contabilidad > Configuración > Servicios fiscales*) con sus métodos `dummy` y
  `getPersona_v2`.
- Redirige al servicio nuevo las consultas de padrón que piden `ws_sr_padron_a5`, así
  el ticket de acceso se pide para `ws_sr_constancia_inscripcion`.
- Cambia el texto del botón del contacto de "AFIP A5" a "ARCA Constancia".
- Al instalarse, borra los tickets de acceso guardados de `ws_sr_padron_a5`.

La URL de homologación usa `awshomo.afip.gov.ar`, porque `awshomo.arca.gob.ar` no envía
el certificado intermedio y la verificación SSL falla.
