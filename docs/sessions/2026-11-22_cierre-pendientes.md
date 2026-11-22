# Sesión 2026-11-22 — Cierre de pendientes (docs, CHANGELOG, deuda)

**Estado**: cambios en working tree **sin commit**. Verificación: `flutter analyze`
**0 issues** · `flutter test` **1041/1041** · `flutter build web` **OK** ·
`dart format` sin cambios.

## Hecho

1. **Fix bug 2026-10-16** (ya estaba en working tree desde la sesión previa): un
   scroll vertical en el paso de impresora ya no dispara el commit ni colapsa el
   formulario. Commit pendiente.
2. **Alias deprecado eliminado**: `Decimal effectiveTotal(CalculationListItem)`
   ya no existe; se usa el getter `CalculationListItem.effectiveTotal`.
   Call-sites de test migrados (`test/unit/calculations_notifier_test.dart`) y
   `import 'package:decimal/decimal.dart'` removido del notifier.
3. **`CHANGELOG.md`**: sección `[Unreleased]` poblada (Added/Changed/Fixed) con
   onboarding `/setup`, vista de plan, `/calculator/new`, wipe local, CI en PR,
   migraciones v1–v3→v17, upgrades de stack, F5, bug 2026-10-16 y AC-001..014.
4. **Docs de sesión al día**: `LATEST.md` y
   `2026-10-11_onboarding-redesign.md` marcan Fase 4 **CERRADA** (commit
   `4883af1`, 2026-10-15) con checklist de limpieza completo.
5. **`docs/PROJECT.md`**: `refresh-project.js` en modo escritura reemplaza
   secciones que no llevan marca `<!-- manual -->` (perdía el layout detallado
   y ponía `MIT` por su cuenta). Restaurado con `git checkout` y actualizado a
   mano: line_length **80** (no 100), `onboarding/` = setup unificado `/setup`,
   licencia MIT. `refresh-project.js --check` seguirá reportando STALE por
   diseño: el archivo es mantenido a mano.
6. **`README.md`**: árbol de `features/onboarding`, versión `0.6.0+14` y suite
   `1041/1041`.
7. **A11y 1.5×**: `EmptyView` desbordaba 1 px (historial vacío y paywall sin
   oferta) → `SingleChildScrollView`; `text_scale_test` **6/6**.
8. **`docs/state/`**: flujo abandonado `modelado-y-extras-5campos` archivado en
   `docs/state/_archive/` (gitignored). Queda solo
   `plan-2026-10-11T19-34-40.json` (phase=4, completed=[0..4]).
9. **Pack sano**: `validate-frontmatter.js` 587/0 · `smoke-test.js` 21/0.

## Pendiente (requiere verbo/acción del dueño)

- **Commit + push** de: fix setup_flow, alias, `EmptyView`, CHANGELOG, docs,
  README.
- **`git stash drop stash@{0}`** ("t3-only", 2026-09-28): su contenido
  (`/calculator/new`, `newMode`) ya está en HEAD → obsoleto.
- **Play Console / RevenueCat**: 11 ítems de `GUIA_PUBLICACION_PLAYSTORE.md` y
  2 USER TASK de `notes/store-compliance.md` (producto `tresdcal_pro_lifetime`,
  entitlement `pro`, offering `default`); backup offline del `.jks`.
- **Opcional**: bump `0.6.0+14` → `0.7.0+15` antes de release; borrar logs de
  raíz (`custom_lint.log` 72 MB, `flutter_0*.log`).
