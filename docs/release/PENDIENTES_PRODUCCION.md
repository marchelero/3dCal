# Pendientes para producción — 3dCalc

**Fecha:** 2026-12-09

**Estado del repo:** HEAD `f75f87c` (2026-11-22), versión `0.7.0+15` (bump aplicado 2026-12-09), sin tags.

**Assets de ficha:** listos en `docs/store/playstore/`.

## 0. Lo que ya está listo

- 6 capturas de teléfono **1080 × 1920** con texto en español.
- Feature graphic **1024 × 500**.
- Ícono **512 × 512**.
- Capturas originales 824 × 1830 y script reproducible `compose.py`.
- `flutter analyze` sin issues y `flutter test` 1041/1041 (verificado el 2026-12-08).
- AAB firmado con la upload key, pero **obsoleto** (ver 1.1).

Archivos para Play Console:

```
docs/store/playstore/01_cotiza_en_segundos.png
docs/store/playstore/02_multiples_filamentos.png
docs/store/playstore/03_resumen_claro.png
docs/store/playstore/04_historial_a_mano.png
docs/store/playstore/05_dashboard_taller.png
docs/store/playstore/06_tu_taller_en_el_bolsillo.png
docs/store/playstore/feature_graphic_1024x500.png
docs/store/playstore/icon_512.png
docs/store/playstore/3dcalc_playstore_assets.zip
```

## 1. Bloqueantes técnicos (repo)

### 1.1 Rebuild del AAB

El AAB actual es del **2026-10-15** y no incluye el onboarding nuevo de `f75f87c`. Play no debe recibir ese binario.

### 1.2 Subir versión — hecho

Ya está aplicado en el repo:

```yaml
version: 0.7.0+15
```

`CHANGELOG.md` tiene la sección `## [0.7.0] - 2026-12-09` con el fix del selector de filamento. El `versionCode` 14 probablemente ya se usó en testing interno; por eso se usa `15`. Verificar que el AAB nuevo tenga `versionCode 15` / `versionName 0.7.0`.

### 1.3 Compilar con la clave de RevenueCat

El proyecto **no** tiene `tool/secrets/revenuecat.dart-define.json`. Si se compila sin la clave, la compra PRO queda desactivada silenciosamente.

Opción A, directa:

```powershell
flutter clean
flutter pub get
flutter analyze
flutter test
flutter build appbundle --release --dart-define=REVENUECAT_GOOGLE_KEY=goog_...
```

Opción B, archivo local (no commitear):

```json
// tool/secrets/revenuecat.dart-define.json
{ "REVENUECAT_GOOGLE_KEY": "goog_..." }
```

```powershell
flutter build appbundle --release --dart-define-from-file=tool/secrets/revenuecat.dart-define.json
```

Verificar que `android/local.properties` no esté forzando una versión vieja y que el AAB nuevo tenga `versionCode 15` / `versionName 0.7.0`.

### 1.4 Commit, tag y push

Revisar primero el árbol sucio actual: `.gitignore`, `skills-lock.json`, `.githooks/`, `docs/memory/` y `docs/store/`. Separar lo del pack de lo del release.

```powershell
git add pubspec.yaml CHANGELOG.md android docs/store docs/release
git commit -m "release: 0.7.0"
git tag -a v0.7.0 -m "3dCalc 0.7.0"
git push origin main --tags
```

El push a `main` dispara CI y el deploy de GitHub Pages con `--base-href=/3dCal/`. Verificar Actions.

### 1.5 Backup del keystore

Copiar fuera del repo, cifrado y en dos lugares:

- `android/upload-keystore.jks`
- `android/key.properties` (passwords y alias)

Ya están ignorados por git; **no commitear**. Sin esta clave no se pueden subir actualizaciones (salvo reset de upload key con Play App Signing).

## 2. Play Console

### 2.1 Producto y RevenueCat

- Crear producto **`tresdcal_pro_lifetime`**: no consumible, **$4.99**, estado **ACTIVE**.
- RevenueCat: proyecto `tresdcal`, cuenta de servicio de Play, entitlement **`pro`**, offering **`default`**, package **`lifetime`**.
- Verificar que el precio y el ID coincidan con `kProProductId` / `kProPriceUsd`.
- Agregar license testers y hacer la prueba desde una instalación de Play (no sideload).

Checklist detallado: `docs/notes/play-sandbox-checklist.md` y `docs/notes/revenuecat-setup.md`.

### 2.2 Ficha de Play

- Nombre, descripción corta (≤80), descripción completa.
- Ícono 512, feature graphic 1024 × 500, 6 capturas 1080 × 1920.
- Categoría: **Herramientas** (o Productividad).
- Email de contacto: `marcheloalbis@gmail.com`.
- Política de privacidad: URL pública.
- Precio: gratis con compra única PRO.

Copy sugerido:

**Título:** `3dCalc — Cotiza impresiones 3D`

**Descripción corta:**
`Calcula filamento, tiempo y precio de tus impresiones 3D. 100% local.`

**Descripción completa:**

> 3dCalc calcula el precio de tus impresiones 3D en segundos: peso, tiempo, filamento, energía, mano de obra y margen. Cotiza en modo Express o Avanzado con múltiples filamentos por pieza.
>
> Guarda tu historial, marca lo vendido, revisa tu dashboard y comparte un resumen claro con tu cliente. Todo funciona sin conexión y tus datos se quedan en tu teléfono. Desbloquea PRO con un pago único.

### 2.3 Data Safety

No marcar “no recopila datos”. Declarar, como mínimo:

- **Historial de compras**: sí, para funcionar y gestionar PRO.
- **Identificadores técnicos / device or other IDs**: sí, usados por RevenueCat y Google Play para validar la compra.
- Finalidad: funcionamiento de la app, compras y prevención de fraude.
- No se vende data; se comparte con RevenueCat/Google Play como proveedores.
- Los datos de las cotizaciones (peso, cliente, precios) son locales; no se envían.

La política de privacidad debe coincidir con esta declaración.

### 2.4 Clasificación y audiencia

- Cuestionario de clasificación de contenido.
- Audiencia objetivo: decidir **10+** o **13+**.
  - Si se selecciona 9–12, se entra en **Familias** y hay requisitos extra.
  - Si la app no es infantil, lo recomendable es **13+** y actualizar el texto legal que hoy dice 10+.
- Anuncios: **no**.
- Compras dentro de la app: **sí** (PRO).
- Noticias/gobierno: **no**.
- Acceso a la app: sin login; funciones principales disponibles; PRO se desbloquea con compra.

### 2.5 Términos separados

Hoy `kPrivacyPolicyUrl` y `kTermsOfServiceUrl` apuntan a la misma página:

`https://sites.google.com/view/calc3dprivacy/p%C3%A1gina-principal`

Crear una página de **Términos de servicio** distinta, actualizar `kTermsOfServiceUrl`, recompilar y volver a subir el AAB.

### 2.6 Release

- Subir el AAB nuevo a **testing interno**, instalar desde Play y completar el sandbox.
- Release notes en español, por ejemplo:
  `Cálculo de filamento, resumen de cotización, historial y dashboard. Funciona sin conexión.`
- Promover a producción con rollout gradual (10% → 50% → 100%).
- Revisar países, precio y disponibilidad.

## 3. Checklist sandbox (11 puntos)

1. AAB compilado con `REVENUECAT_GOOGLE_KEY`.
2. Producto `tresdcal_pro_lifetime` activo a $4.99.
3. RevenueCat: entitlement `pro`, offering `default`, package `lifetime`.
4. License testers cargados en Play Console.
5. AAB en testing interno.
6. Instalar desde Play, no por sideload.
7. Compra PRO completa.
8. Restaurar compra.
9. Cancelar / reembolsar y verificar que el entitlement se revierta.
10. RevenueCat → Customers muestra el entitlement `pro`.
11. Precio, moneda y disponibilidad correctos.

## 4. Después de publicar

- Verificar CI y GitHub Pages (`/3dCal/`).
- Confirmar tag `v0.7.0`.
- Revisar crashes, compras y reseñas los primeros días.
- Opcional: borrar logs viejos de la raíz (`custom_lint.log`, `flutter_0*.log`).

## 5. Nota sobre las capturas

Se tomaron del build web con `WEB_UNLOCK_ALL` activo. Por eso aparece el distintivo **PRO** y el modo Avanzado está desbloqueado. Representan la experiencia completa; si se quiere mostrar la versión gratuita, hay que recompilar el web con el desbloqueo apagado y recapturar.
