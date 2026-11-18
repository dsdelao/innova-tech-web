# Landing de productos y proyectos Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Crear `/productos.html`, una página en español que separa los productos propios de los proyectos de clientes, con una sola CTA de diagnóstico y medición de clics a Telegram.

**Architecture:** Página HTML estática nueva con estilos scoped en la hoja de estilos existente. Se reutilizan el nav/footer del sitio, el delegado de eventos GA4 y el Calendly actual. Solo se tocan archivos ES y la fuente de la home para añadir el enlace "Productos".

**Tech Stack:** HTML5, CSS existente (`css/style.css`, `css/ink-theme.css`), JS delegado (`js/analytics-events.js`), Python stdlib para las comprobaciones, Vite/React solo para regenerar la home desde `landing-src/`.

**Spec:** `/root/innova-tech/site/docs/superpowers/specs/2026-11-18-landing-productos-proyectos-design.md`

## Global Constraints

- Idioma: español de México, trato de "tú".
- Cifras permitidas en texto visible: solo `1998` y `15`.
- Nombres exactos: `Maya / ODO Guía`, `QR`, `Pedidos Express`, `Conecta`, `Archviz`, `Cursos`, `INNOVA IA`, `FerrePOS`, `Jarvis`, `InnovaBot`, `TeleAlert`, `ID UPM`, `SCG UPM`, `Mundial 2026`.
- No usar como nombre de producto: `Open WebUI`, `SITALA Conecta`.
- No enlazar: `jarvis.innova-tech.com.mx`, `liga.innova-tech.com.mx`, `api.innova-tech.com.mx`.
- CTA principal exacta: `Agenda tu diagnóstico gratis` → `https://calendly.com/delao1212/llamada-de-diagnostico-estrategico`.
- GA4: `G-GWN8LD8PZK`. Evento nuevo: `telegram_click`.
- `DESIGN.md` es la fuente de verdad visual; evitar "hero + card grid" genérico, gradientes decorativos y glassmorphism.
- La página nueva no requiere JS para mostrar contenido y no carga `js/asistente-innova.js`.
- No modificar `en/`, `ru/`, `zh/`, `landing/`, ni renombrar `Open WebUI` fuera de la página nueva.

## Review Focus

- **Sin JS:** las 11 tarjetas y los dos bloques deben estar en el HTML servido → prueba `page` en la Tarea 2.
- **Enlaces inválidos:** ninguna tarjeta debe apuntar a un backend, a un `401` ni a un destino inventado → prueba `page` en la Tarea 2.
- **CTA compitiendo:** solo las dos instancias de "Agenda tu diagnóstico gratis" pueden ir a Calendly; las acciones de tarjeta no pueden ser ventas → prueba `page` en la Tarea 2.
- **Muros de acceso y "sin acceso":** "Ver en vivo" debe nombrar el destino en `aria-label`; Jarvis y TeleAlert no deben tener enlace → prueba `page` en la Tarea 2.
- **Alcance del renombre y la navegación:** las traducciones y la landing compilada no cambian por el renombre; solo se añade el enlace de navegación → prueba `nav` en la Tarea 5.

---

### Task 1: Comprobaciones de aceptación

**Files:**
- Create: `check_productos.py`

**Interfaces:**
- Produces: `python3 check_productos.py . page|style|analytics|nav|all`; imprime `OK <suite>` y termina con `0` cuando pasa, o `FALTA <detalle>` y termina con `1`.

- [ ] **Step 1: Crear el verificador con las cinco suites**

Escribir `check_productos.py` con `argparse` y `html.parser`. Cada suite debe comprobar lo siguiente y mostrar `FALTA ...` en el primer incumplimiento:

- `page`: existe `productos.html`; exactamente un `<h1>` con texto `Lo que construimos y sigue operando`; presentes `// PRODUCTOS Y PROYECTOS`, `// BLOQUE A — PRODUCTOS PROPIOS`, `// BLOQUE B — PROYECTOS DE CLIENTES`, `// SIGUIENTE PASO`; los 14 nombres de Global Constraints; dos anclas con texto `Agenda tu diagnóstico gratis` y el href de Calendly; `Escríbenos` → `contacto.html`; los 14 destinos exactos de la tabla §6.3 del spec; ausentes `Open WebUI`, `SITALA Conecta` y los tres hosts prohibidos; en el texto visible (etiquetas eliminadas) no hay números salvo `1998`/`15`; todo `<a>` con texto `Ver en vivo` lleva `aria-label="Ver en vivo: <nombre>"`; no hay `<script src="js/asistente-innova.js">`.
- `style`: `css/style.css` contiene los selectores `.productos-shell`, `.productos-hero`, `.productos-block`, `.productos-grid`, `.productos-card`, `.productos-note`, `.productos-cta`.
- `analytics`: `js/analytics-events.js` contiene `t.me`, la clave `'telegram'` y el valor `'telegram_click'`.
- `nav`: los cinco archivos ES (`index.html`, `capacitaciones.html`, `cursos.html`, `contacto.html`, `proyectos.html`) contienen `href="productos.html"`; ningún archivo bajo `en/`, `ru/`, `zh/` lo contiene; `sitemap.xml` contiene `<loc>https://innova-tech.com.mx/productos.html</loc>`; `landing-src/src/content.ts` contiene `label: "Productos"` con `target: "productos.html"` y `href: "productos.html"`; no existe `assets/index-lpUwV-MC.js` y existe al menos un `assets/index-*.js`.
- `all`: ejecuta las cuatro anteriores.

- [ ] **Step 2: Ejecutar el verificador y confirmar que falla**

Run: `python3 check_productos.py . page`
Expected: `FALTA productos.html` y código de salida `1`.

- [ ] **Step 3: Commit**

```bash
git add check_productos.py
git commit -m "test: acceptance checks for productos landing"
```

### Task 2: Página `productos.html`

**Files:**
- Create: `productos.html`
- Test: `check_productos.py`

**Interfaces:**
- Consumes: `check_productos.py` suite `page` de la Tarea 1.
- Produces: `/productos.html` con los bloques `#productos` y `#proyectos`, las clases `.productos-*` y los enlaces de la tabla §6.3.

- [ ] **Step 1: Crear la cabecera y la estructura**

Copiar la cabecera de `proyectos.html` `<head>` (GA4, `js/analytics.js`, `js/analytics-events.js`, fuentes, `css/style.css`, `css/ink-theme.css`), cambiando title, meta description, canonical y og:url a `https://innova-tech.com.mx/productos.html`. Añadir el nav y el footer del sitio. No incluir `js/asistente-innova.js`. Añadir `<main id="contenido">`.

- [ ] **Step 2: Escribir el hero y los dos bloques**

Dentro de `<main>`, en este orden:

- `<section class="productos-hero">` con el eyebrow `// PRODUCTOS Y PROYECTOS`, el `<h1>` exacto, un párrafo que diga que hay herramientas propias y sistemas entregados a clientes, el ancla de Calendly con `aria-label="Agenda tu diagnóstico gratis (abre en otra pestaña)"`, y los enlaces internos `Ver productos ↓` → `#productos` y `Ver proyectos ↓` → `#proyectos`.
- `<section class="productos-block" id="productos">` con `// BLOQUE A — PRODUCTOS PROPIOS` y 11 `<article class="productos-card">`, uno por producto, con `<h3>` y los hechos de §6.4 del spec. Las acciones y destinos son exactamente los de la tabla §6.3. Jarvis y TeleAlert terminan con `<p class="productos-note">` y sin `<a>`.
- `<section class="productos-block" id="proyectos">` con `// BLOQUE B — PROYECTOS DE CLIENTES` y tres `<article class="productos-card">`: ID UPM, SCG UPM, Mundial 2026. Cada "Ver en vivo" lleva `aria-label="Ver en vivo: <nombre>"`.
- `<section class="productos-cta">` con `// SIGUIENTE PASO`, `¿Quieres algo así en tu organización?`, la misma ancla de Calendly y `Escríbenos` → `contacto.html`.

Usar los nombres y destinos de Global Constraints sin añadir cifras, precios ni promesas.

- [ ] **Step 3: Verificar la suite `page`**

Run: `python3 check_productos.py . page`
Expected: `OK page`.

- [ ] **Step 4: Verificar balance HTML**

Run: `python3 check_html.py .`
Expected: termina con `27/27 balanceadas` (26 anteriores + la nueva).

- [ ] **Step 5: Commit**

```bash
git add productos.html
git commit -m "feat: add productos landing page"
```

### Task 3: Estilos scoped

**Files:**
- Modify: `css/style.css` (añadir bloque al final, sin reestructurar el archivo)
- Test: `check_productos.py`

**Interfaces:**
- Consumes: clases producidas en la Tarea 2.
- Produces: reglas `.productos-*` que rigen solo esta página.

- [ ] **Step 1: Añadir las reglas**

Añadir al final de `css/style.css` un bloque con losselectores `.productos-shell`, `.productos-hero`, `.productos-block`, `.productos-grid`, `.productos-card`, `.productos-note`, `.productos-cta`. Usar tokens existentes de `:root`, espaciado en múltiplos de 4, el acento solo en `.productos-cta`, superficies sólidas y una composición asimétrica. No introducir hex nuevos, gradientes ni `backdrop-filter`.

- [ ] **Step 2: Añadir foco y movimiento reducido**

Añadir `:focus-visible` para los enlaces dentro de `.productos-shell` y una regla `@media (prefers-reduced-motion: reduce)` si se usa alguna transición. Ajustar `.productos-grid` a una columna en móvil.

- [ ] **Step 3: Verificar la suite `style` y el HTML**

Run: `python3 check_productos.py . style && python3 check_html.py .`
Expected: `OK style` y `27/27 balanceadas`.

- [ ] **Step 4: Commit**

```bash
git add css/style.css
git commit -m "style: scope productos landing styles"
```

### Task 4: Evento `telegram_click`

**Files:**
- Modify: `js/analytics-events.js`
- Test: `check_productos.py`

**Interfaces:**
- Consumes: delegado existente `tipoDeEnlace(href)` y mapa `EVENTO`.
- Produces: `telegram_click` para cualquier `<a href>` con `t.me`.

- [ ] **Step 1: Ampliar la clasificación de enlaces**

En `tipoDeEnlace`, añadir antes del `return null`: si `h.indexOf('t.me/') !== -1`, devolver `'telegram'`. En `EVENTO`, añadir `telegram: 'telegram_click'`. No crear otro listener ni modificar el ignore de `.ain-root`.

- [ ] **Step 2: Verificar la suite `analytics`**

Run: `python3 check_productos.py . analytics`
Expected: `OK analytics`.

- [ ] **Step 3: Commit**

```bash
git add js/analytics-events.js
git commit -m "feat: track Telegram link clicks"
```

### Task 5: Navegación, enlace cruzado y sitemap

**Files:**
- Modify: `capacitaciones.html`, `cursos.html`, `contacto.html`, `proyectos.html`, `landing-src/src/content.ts`, `sitemap.xml`, `index.html`, `assets/`
- Test: `check_productos.py`

**Interfaces:**
- Consumes: `/productos.html` de la Tarea 2.
- Produces: enlace "Productos" en el nav y footer ES, enlace cruzado en `proyectos.html`, URL en el sitemap y home regenerada.

- [ ] **Step 1: Añadir el enlace en las páginas ES estáticas**

En `capacitaciones.html`, `cursos.html`, `contacto.html` y `proyectos.html`, añadir `<li><a href="productos.html">Productos</a></li>` después de la entrada de `Proyectos` en `<ul class="navbar__menu">` y en la columna "Navegación" del footer. En `proyectos.html`, además, añadir junto al hero un enlace visible `¿Buscas las herramientas propias? Ver Productos` → `productos.html`. No tocar `en/`, `ru/` ni `zh/`.

- [ ] **Step 2: Añadir el enlace a la fuente de la home**

En `landing-src/src/content.ts`, añadir `{ label: "Productos", target: "productos.html" }` al array `nav` justo después de `Proyectos`, y `{ label: "Productos", href: "productos.html" }` a la columna "Navegación" del footer. No cambiar ninguna cadena `Open WebUI`.

- [ ] **Step 3: Regenerar la home**

Run (desde `landing-src/`):

```bash
LANDING_BASE=/ LANDING_OUTDIR=../.landing-root LANDING_OUTFILE=../.landing-root/index.html npm run build
```

Copiar `.landing-root/index.html`, `.landing-root/assets/index-*.js` y `.landing-root/favicon.ico` a la raíz de `site/`. Borrar `assets/index-lpUwV-MC.js` y el directorio `.landing-root/` (no se commitea). Verificar que `index.html` referencia solo el bundle nuevo.

- [ ] **Step 4: Añadir la URL al sitemap**

Insertar antes de `</urlset>`:

```xml
  <url>
    <loc>https://innova-tech.com.mx/productos.html</loc>
    <xhtml:link rel="alternate" hreflang="es" href="https://innova-tech.com.mx/productos.html"/>
  </url>
```

- [ ] **Step 5: Verificar la suite `nav`, el HTML y el alcance**

Run:

```bash
python3 check_productos.py . nav
python3 check_productos.py . all
python3 check_html.py .
git status --short
```

Expected: `OK nav`, `OK page`, `OK style`, `OK analytics`, `OK nav`, `27/27 balanceadas`. En `git status --short` no debe aparecer ningún archivo bajo `en/`, `ru/`, `zh/` ni `landing/`; `landing-src/src/content.ts` aparece solo por el cambio de navegación y ningún cambio elimina `Open WebUI` fuera de la página nueva.

- [ ] **Step 6: Commit**

```bash
git add capacitaciones.html cursos.html contacto.html proyectos.html landing-src/src/content.ts sitemap.xml index.html assets favicon.ico
git commit -m "feat: link productos landing from navigation and sitemap"
```

### Task 6: Publicación de revisión en `dev-web`

**Files:**
- No hay modificaciones nuevas en el repo; despliegue de los archivos de las tareas anteriores.

**Interfaces:**
- Consumes: commits de las Tareas 2-5.
- Produces: `http://192.168.1.64/productos.html` y la home con el enlace "Productos".

- [ ] **Step 1: Copiar a `dev-web` con rutas explícitas**

Usar el procedimiento de `02-servidores/sitio-dev-web.md` con la contraseña inyectada como variable de entorno `DEVWEB_PASS` (nunca escrita en el repo). Copiar cada archivo a su subdirectorio destino, nunca con rutas planas:

```bash
scp productos.html capacitaciones.html cursos.html contacto.html proyectos.html sitemap.xml index.html favicon.ico root@192.168.1.64:/var/www/html/
scp css/style.css root@192.168.1.64:/var/www/html/css/
scp js/analytics-events.js root@192.168.1.64:/var/www/html/js/
scp assets/* root@192.168.1.64:/var/www/html/assets/
ssh root@192.168.1.64 'chown -R www-data:www-data /var/www/html'
```

- [ ] **Step 2: Verificar HTTP y navegación**

Run:

```bash
curl -fsS -o /dev/null -w '%{http_code}\n' http://192.168.1.64/productos.html
curl -fsS http://192.168.1.64/index.html | grep -c 'productos.html'
```

Expected: `200` y un valor `>= 2` (nav y footer).

- [ ] **Step 3: Revisión visual final**

Abrir `http://192.168.1.64/productos.html` a ancho de escritorio y móvil. Aplicar la rúbrica de `reviewing-interface-quality` o el agente `interface-reviewer`, según `AGENTS.md`. Corregir solo dentro de `.productos-*` y repetir los pasos 1-2 si hay cambios. No publicar en producción sin aprobación explícita.
