# Página de la suite de plugins (para continuar en un chat nuevo)

Estado al 13/12/2026, 11:50 (Ecuador). Rama `plugins-borrador`, todavía SIN publicar en locoviniaudio.net.

## Qué hay
- `plugins/index.html`: página completa (portada, cifras, por qué las hice, la suite, VOZ, EQ, MASTER, preguntas, contacto). Fernando aprobó los textos.
- `plugins/img/master-*.webp`: 10 capturas reales del MASTER (v0.4.8), sacadas del Dropbox `/capturas publicacion locoviniAUDIO MASTER` y recortadas sin la barra de Cubase. Fernando aceptó usar esa versión.
- `plugins/_build.py`: generador de la página (toma el CSS, el logo y el menú de `index.html`). Uso: `python3 _build.py final plugins/index.html`. Con `preview`, agrega la franja de "Vista previa".
- Vista previa privada: https://claude.ai/artifact/3j4bcALiv7Tp2foR7pGUJp

## Decisiones de Fernando
- Los plugins NO están a la venta. La página muestra que crea sus propias herramientas, y eso le da valor a su trabajo. El cierre lleva a sus servicios por WhatsApp.
- No nombrar las marcas en que se basaron (FabFilter, Soothe, Spectre, Noiseworks, etc.).
- Hoy se publica solo con imágenes. Los audios de antes y después se agregan cuando los artistas den su autorización.

## Avance 13/12/2026, 11:55
- Listas las capturas de VOZ en `plugins/img/`: voz-picos, voz-dinamica, voz-gate, voz-respiraciones, voz-sibilancia, voz-boca, voz-limpieza (sin barra de Cubase) y voz-cubase-ara (Cubase completo con VOZ en la zona inferior, para mostrar que trabaja como ARA). Falta meterlas en la página (galería de VOZ).
- En `index.html` (inicio) ya están "Plugins" en el menú y el bloque corto antes de "Trayectoria".
- Siguiente: Fernando abre el EQ en otra sesión de Cubase y Claude saca las capturas del EQ.

## Avance 13/12/2026, 16:25
- Página rehecha con muchas capturas (pedido de Fernando): portada con collage de VOZ, EQ y MASTER; foto en cada tarjeta de la suite; miniatura en CADA módulo (recorte de la parte que lo distingue, carpeta img/mini) que abre la captura grande en un visor; se quitaron las galerías.
- Capturas del EQ: recortadas de la publicación de Instagram del 30/11 (v1.11); Suavizar agudos y Aire (v1.18) subidas por Fernando a Dropbox; Plugin externo del MASTER (v0.7.0, con UADx Ampex ATR-102) sacada por Claude en la Mac. Ya todos los módulos tienen foto (27).
- Vista previa actualizada; Fernando la está revisando. NO publicar hasta que él apruebe.

## Falta
1. Capturas en la PC del estudio (Cubase, con una sesión real): una por módulo de VOZ (Picos, Dinámica, Gate, Sibilancia, Respiraciones, Ruidos de boca, Limpieza de ruido) y de los módulos del EQ. Hacer galerías como la del MASTER (lista GAL en `_build.py`) y reemplazar los recuadros de VOZ y EQ (función `shot`, parámetro img).
2. Agregar "Plugins" (/plugins/) al menú y un bloque corto en la página de inicio (`index.html`).
3. Unir la rama a main, verificar en locoviniaudio.net/plugins (también en el celular) y avisar a Fernando.
