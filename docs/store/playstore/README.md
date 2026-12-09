# 3dCalc — Assets para Google Play

Generados el **2026-12-09** desde el build web actual (`build/web`, HEAD `f75f87c`) con datos demo locales.

## Archivos listos para subir

| Archivo | Uso en Play Console | Medida |
|---|---|---|
| `01_cotiza_en_segundos.png` | Captura de teléfono 1 | 1080 × 1920 |
| `02_multiples_filamentos.png` | Captura de teléfono 2 | 1080 × 1920 |
| `03_resumen_claro.png` | Captura de teléfono 3 | 1080 × 1920 |
| `04_historial_a_mano.png` | Captura de teléfono 4 | 1080 × 1920 |
| `05_dashboard_taller.png` | Captura de teléfono 5 | 1080 × 1920 |
| `06_tu_taller_en_el_bolsillo.png` | Captura de teléfono 6 | 1080 × 1920 |
| `feature_graphic_1024x500.png` | Gráfico de funciones | 1024 × 500 |
| `icon_512.png` | Ícono de la app | 512 × 512 |

También se puede usar el ZIP `3dcalc_playstore_assets.zip` con los 8 archivos.

## Orden y texto de las capturas

1. **Cotiza en segundos** — cálculo Express con 85 g, 3 h 20 min, PLA Bambu Lab, descuento 10%, total Bs. 28,39.
2. **Múltiples filamentos en una sola pieza** — modo Avanzado con PLA Negro, PETG Azul y PLA Blanco; total Bs. 34,94.
3. **Un resumen que lo explica todo** — reporte de cotización con peso, tiempo, cantidad, descuento y total.
4. **Tus cotizaciones siempre a mano** — historial con 5 cotizaciones, 3 vendidas y búsqueda/filtros.
5. **Mira cómo crece tu taller** — dashboard con 5 cotizaciones, 3 vendidas, 60% de conversión y Bs. 206,39 cotizados.
6. **Tu taller 3D en el bolsillo** — inicio de la app y acceso a catálogos, historial y dashboard.

## Reproducibilidad

- `raw2x/` contiene las capturas originales 824 × 1830 (devicePixelRatio 2) tomadas con Playwright desde `http://localhost:8099/`.
- `compose.py` genera todas las imágenes finales con Pillow. Requiere Segoe UI (`C:/Windows/Fonts/segoeuib.ttf` y `segoeui.ttf`).
- `icon_source.png` es el ícono base tomado de `web/icons/Icon-512.png`.

```bash
python compose.py
```

## Nota sobre PRO

Las capturas se tomaron del build web, donde `WEB_UNLOCK_ALL` está activo. Por eso aparece el distintivo **PRO** y el modo Avanzado está desbloqueado. Si se quiere mostrar la experiencia gratuita, hay que compilar el web con el desbloqueo desactivado y volver a capturar; para la ficha de Play, estas imágenes representan la experiencia completa/PRO.
