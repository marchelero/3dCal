# Sesión 2026-11-22 — Cierre de pendientes (docs, CHANGELOG, deuda)

**Estado**: working tree **sin commit**. `flutter analyze` 0 issues ·
`flutter test` **1041/1041** · `flutter build web` OK.

- Detalle: `docs/sessions/2026-11-22_cierre-pendientes.md`.
- Hecho: alias `effectiveTotal(...)` eliminado · `CHANGELOG [Unreleased]`
  poblado · Fase 4 del onboarding marcada CERRADA (`4883af1`) · `PROJECT.md` y
  `README.md` al día · `EmptyView` sin overflow a 1.5× (text_scale 6/6) · state
  abandonado archivado · pack 587/0 y 21/0.
- Pendiente: **commit + push** · `git stash drop` del `t3-only` (ya en HEAD) ·
  Play Console/RevenueCat (externo).

---

# Sesión 2026-10-11 — Rediseño del onboarding / configuración inicial — CERRADO

**Actualizado: 2026-11-22** — Fases 1–4 COMPLETADAS. El rediseño se commiteó en
`4883af1` (2026-10-15). Queda **1 fix sin commit** del 2026-10-16 (scroll
vertical en el paso de impresora ya no commitea) con test de regresión verde
(suite setup **49/49**).

- **PRD**: `docs/prds/2026-10-11_1045-redesign-onboarding-flow.prd.md` ·
  **Plan**: `docs/plans/2026-10-11_1553-redesign-onboarding-flow.plan.md` ·
  **Estado flow**: `docs/state/plan-2026-10-11T19-34-40.json` (phase=4,
  completed=[0..4]).
- **Cierre 2026-11-22**: docs refrescados, `CHANGELOG [Unreleased]` poblado,
  alias `effectiveTotal(...)` eliminado (getter `CalculationListItem.effectiveTotal`).
- **Pendiente**: commit del fix 2026-10-16 · `stash@{0}` "t3-only" (28-sep) ya
  implementado en HEAD → descartable con verbo · checklist Play sandbox
  (externo, 11 ítems).


## Sesión previa — 2026-10-10 — Vista de plan (Gratis/Pro) en Settings — CERRADO

**Última sesión: 2026-10-10** — sección **"Plan"** en Settings: **fila
compacta** (título + estado + chevron) que abre un **bottom sheet** con el
comparador Gratis vs Pro (badge + listas + CTA), en los 5 idiomas. TDD. Suite
**1004/1004**, analyze **0 issues**, build web **OK**. **Feature sin commit**
(solo con verbo).

- **PRD**: `docs/prds/2026-10-10_2313-settings-plan-view.prd.md` (rev v2) ·
  **Plan**: `docs/plans/2026-10-10_2313-settings-plan-view.plan.md` (rev v2).
- **Reporte**: `docs/reports/2026-10-10_settings-plan-view.report.md` ·
  **Auditoría**: `docs/audits/2026-10-10_settings-plan-view.audit.md`.
- **Historia v1→v2**: la v1 hizo un card embebido; el dueño lo sintió "muy
  largo, tapa el resto" → v2 = fila compacta + bottom sheet (decidido con el
  dueño; detalle con ambas listas).
- **Destacados**: `_PlanTile`/`_showPlanSheet`/`_PlanSheetBody` en
  `settings_page.dart` (antes de Empresa); 10 claves l10n en abstract + 5 impls
  (paridad forzada); test `test/widget/settings_plan_test.dart` (5).
- **Desviación consciente**: copy del CTA/badge Pro distinto a
  `settingsGoProAction`/"PRO" para no duplicar strings (rompía regresión).
- **Pendiente**: commit/push (solo con verbo); si se commitea el CI usar
  `git add -f .github/workflows/ci.yml` (`.github/` en `.gitignore`).
- Detalle: `docs/sessions/2026-10-10_settings-plan-view.md`.

## Sesión previa — Remediación de brechas AC-001..AC-014 (COMMITEADO)

- **2026-10-10**: 14/14 criterios del PRD de remediación. Suite **999/999**,
  analyze **0 issues**, build web **OK**. **Commit `f5fb310`** (33 archivos) ya
  **pusheado** a `origin/main`; el push disparó `deploy.yml`.
- **PRD**: `docs/prds/2026-10-10_1600-gap-remediation.prd.md` · **Plan**:
  `docs/plans/2026-10-10_1615-gap-remediation.plan.md` · **Reporte**:
  `docs/reports/2026-10-10_gap-remediation.report.md` · **Auditoría**:
  `docs/audits/2026-10-10_gap-remediation.audit.md`.
- **Destacados**: AC-001 tope de cantidad; AC-002 validación de gramos; AC-003
  identidad del borrador parcial (`partialId`); AC-004 **nuevo**
  `LocalDataWipeService` + sección «Borrar datos» en Settings; AC-008 manifest
  PWA; AC-010 **nuevo** CI en PR; AC-011 **nuevo** test migración v1/v2/v3→v17;
  AC-012 checklist sandbox; AC-005/006/007/009 l10n ×6.
- Detalle: `docs/sessions/2026-10-10_gap-remediation.md`.

## Día previo — Upgrades de stack y release gates (commiteados)

- **2026-10-09 (tarde)**: drift 2.35.2 + riverpod 3.4.3 + sqlite3 3.7.0; web
  assets refrescados (smoke web manual pendiente). Detalle:
  `2026-10-09_dep-upgrades-drift235-riverpod343.md`.
- **`8fd49ab` chore:** release gates 3/3 — URLs legales → Google Sites
  calc3dprivacy (terms = misma página), `*.jks` en `.gitignore` raíz,
  `sqlite3_flutter_libs` directa→transitiva. Detalle: `2026-10-09_release-gates.md`.
- **`d489725` fix:** F5 amortización fuera del costo y de los reportes.
  Detalle: `2026-10-09_f5-excluye-amortizacion.md`.
- Commits previos: `cf3c065` (Tier 2), `dd85004` (Tier 1), `33a2d44` (Tier 0).
- USER TASK: pegar URLs privacy/terms en Play Console; backup offline del `.jks`.
- Formato: NO correr `dart format --line-length 100` (repo va a 80).
