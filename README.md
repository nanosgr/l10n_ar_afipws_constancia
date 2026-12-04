# l10n_ar_afipws_constancia

Módulo para Odoo 19.0 que hace que `l10n_ar_fiscal_ws` (ingadhoc) consulte el padrón de
ARCA con el servicio `ws_sr_constancia_inscripcion`, en lugar del deprecado
`ws_sr_padron_a5`.

Ver [l10n_ar_afipws_constancia/README.rst](l10n_ar_afipws_constancia/README.rst).

## Uso con Doodba

`repos.yaml`:

```yaml
./l10n_ar_afipws_constancia:
  defaults:
    depth: $DEPTH_DEFAULT
  remotes:
    nanosgr: https://github.com/nanosgr/l10n_ar_afipws_constancia.git
  target: nanosgr $ODOO_VERSION
  merges:
    - nanosgr $ODOO_VERSION
```

`addons.yaml`:

```yaml
l10n_ar_afipws_constancia:
  - l10n_ar_afipws_constancia
```
