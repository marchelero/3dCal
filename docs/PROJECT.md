# Project Context

> Source of truth: actual project files (pubspec.yaml, lib/, etc.)
> Edit `Conventions` / `Non-Negotiables` / `Architecture Notes` sections manually — they are preserved across refreshes.

## Identity
- **Name**: 3dcal (3D Cal — Calculadora de Precios para Impresion 3D)
- **Type**: mobile + web app
- **Description**: Calculadora reactiva de precios para impresiones 3D con calculo multi-material, catalogo local de filamentos e impresoras, historial y dashboard de ganancias reales vs cotizadas. 100% offline, sin auth, sin backend.

## Stack
- **Language**: Dart (3.13, null safety estricto; sdk constraint `^3.12.0`)
- **Framework**: Flutter (3.47+ estable, soporte web + mobile desde mismo codebase)
- **Runtime / Build**: Flutter SDK + MaterialApp 3 / Cupertino segun plataforma
- **Package manager**: pub (pubspec.yaml)
- **State management**: Riverpod 3.x (inyeccion manual, sin codegen — no hay `@riverpod` en lib/). NO setState en vistas dinamicas
- **Database**: drift 2.x (SQLite cross-platform — Isar NO anda en web, drift es la unica opcion seria para paridad total). schemaVersion 17
- **Money math**: paquete `decimal` (prohibido `double` en motor de calculo)
- **Charts**: `fl_chart` (bar chart dashboard)
- **Payments**: `purchases_flutter` (RevenueCat) — paywall Pro, gates, revocacion en boot
- **i18n**: 5 locales (es_BO default, en_US, de_DE, fr_FR, pt_BR); moneda BOB hardcoded
- **Backup**: JSON local + firma HMAC-SHA256 (`crypto`, clave por dispositivo)
- **Deployment**: web = build estatico; mobile = debug APK / eventual store
- **Test**: flutter_test (unit + widget)

## Conventions
- Idiomas: espanol en UI, comentarios tecnicos en espanol. Codigo (variables, funciones) en ingles.
- Estilo: dart format + dart analyze. line_length 80 (NO usar --line-length 100).
- Commits: conventional commits (feat, fix, refactor, docs, test, chore, perf).
- Branching: main estable, feature/xxx para trabajo.
- Estructura: feature-first (ver Directorio).

## Directory Layout
```
lib/
  main.dart                    # bootstrap async (SharedPreferences) + ProviderScope
  app.dart                     # MaterialApp.router + themes
  core/
    backup/                    # export/import JSON + firma HMAC-SHA256
    constants/                 # kDefaultKwhRate, etc
    database/                  # AppDatabase (drift, schema v17)
    money/                     # decimal helpers, formatters BOB
    router/                    # app_router (go_router)
    storage/                   # DraftStorage (SharedPreferences)
    theme/                     # AppTheme.light/dark + tokens
  features/
    calculation/               # motor + Home + Calculator + History + detail
    catalog/
      filaments/               # CRUD filamentos
      printers/                # CRUD impresoras
    dashboard/                 # chart ganancias reales vs cotizadas
    entitlement/               # Pro: RevenueCat, paywall, revocacion
    legal/                     # privacy / terms
    onboarding/                # setup unificado `/setup` (6 pasos, gate impresora/filamento)
    settings/                  # params globales
    splash/
  l10n/                        # AppStrings + es_bo/en_us/de_de/fr_fr/pt_br
  shared/
    widgets/                   # design-system primitives (StatTile, SectionCard, etc)
test/
  unit/                        # motor, repos, backup (HMAC), contraste WCAG
  widget/                      # pages + drafts + text-scale 1.5×
docs/
  prds/ reports/ sessions/     # requisitos / verificacion / snapshots
```

## License
MIT (ver `LICENSE`) — heredada del proyecto del usuario.

## Non-Negotiables
- **No backend**: 100% local. Cero red. Cero auth. Privacidad absoluta.
- **No doubles en dinero**: motor de calculo con `decimal` o `int` centavos. `double` solo en formateo final.
- **No setState en vistas dinamicas**: solo Riverpod notifiers para estado
  que afecta logica de negocio o persistencia (datos de cotizacion,
  catalogo, settings, listas observables). Se **permite** `setState` para
  estado puramente UI local y efimero que NO se persiste ni se comparte
  entre widgets: busy/loading, focus, page index de stepper, dropdown
  selection efimero, image bytes en captura, etc. El estado de negocio
  siempre va por Riverpod; el flicker de UI local no. (BUG-006)
- **Regla del 95%**: modo Express visible por defecto (3 inputs).
- **No cloud sync**: cualquier feature de sync es out of scope MVP.
- **License**: MIT (ver `LICENSE`).

## Architecture Notes
```
- Drift reemplaza Isar (justificada: Isar v3 no compila en Flutter Web).
  Migrar a Isar v4 cuando estabilice web es opcion futura, NO MVP.
- Riverpod 3.x con inyeccion manual (`riverpod_annotation` esta en el
  pubspec pero NO se usa en lib/ — sin `@riverpod`). Notifier/AsyncNotifier
  para estado de negocio; setState solo para UI local efimero (ver Non-Negotiables).
- Calculation Engine es clase pura sin dependencias de Flutter — testeable
  sin WidgetTester.
- drift genera DAOs tipados. Embedded lists se modelan con tablas
  child + FK, no @Embedded (drift no soporta igual que Isar).
- Web = mismo codigo, build con `flutter build web`.
- IndexedDB es backend de drift en web (via sqlcipher_wasm o sqlite3.wasm).
```

## Open Questions
- (resolver durante implementacion, no bloquean PRD)
  - Drift web backend: `drift_flutter` con `sqlite3_wasm` vs `package:drift/web/worker.dart`. Default: `drift_flutter` por simplicidad.
  - Charts en web: fl_chart funciona en canvas web sin cambios. Default OK.
  - Tamaños de fuente y densidad: configurable via theme, default M3.
