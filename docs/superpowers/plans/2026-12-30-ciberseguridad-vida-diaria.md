# Nota de ciberseguridad para la vida diaria — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Publicar una nota editorial en español sobre cinco amenazas cotidianas de 2026, con fuentes oficiales enlazadas, recomendaciones prácticas, imágenes con licencia clara y una CTA de ciberseguridad.

**Architecture:** Página HTML estática nueva en `/notas/ciberseguridad-vida-diaria.html`, con estilos scoped añadidos a `css/style.css`. Reutiliza la navegación, analytics, footer y tokens del sitio estático; no requiere JavaScript para leer el contenido. Los recursos visuales se alojan localmente en `img/notas/`.

**Tech Stack:** HTML5 semántico, CSS existente, JSON-LD `BlogPosting`, Open Graph, Python stdlib para validación HTML y enlaces.

**Spec:** Descripción aprobada en la conversación del 30 de diciembre de 2026; material editorial proporcionado por el usuario.

## Global Constraints

- Idioma: español de México, trato de “tú”.
- Audiencia: usuarios finales, familias, estudiantes y trabajadores.
- No inventar cifras, incidentes, fechas, autores ni fuentes.
- Mantener la advertencia explícita de que las cifras reclamadas por atacantes no están verificadas de forma independiente.
- No usar texto dentro de imágenes nuevas; cada imagen informativa debe tener `alt`.
- No modificar `en/`, `ru/`, `zh/` ni la landing compilada.
- HTML/CSS estático; la nota debe funcionar sin JavaScript.
- Toda interacción de compartir debe ser un enlace nativo; no añadir botones sin funcionalidad.
- CTA principal: `Revisar mi seguridad` → `contacto.html?interes=Ciberseguridad`.

## Review Focus

- **Fuentes:** cada dato externo debe enlazar al organismo mencionado o a su fuente oficial, y el texto no debe presentar como verificada una cifra que el material marca como reclamada.
- **Legibilidad móvil:** el contenido largo debe mantener una columna legible, listas accionables y una tabla que no desborde en 390 px.
- **Accesibilidad:** un solo `h1`, jerarquía continua, skip link, foco visible, `alt` informativos y enlaces de compartir con nombres completos.
- **Licencias:** las imágenes locales deben conservar crédito/licencia en la página y no aparentar ser material propio de Innova-Tech.
- **Descubrimiento:** la página debe estar enlazada desde las páginas estáticas ES y el sitemap, sin fabricar versiones traducidas.

---

### Task 1: Crear verificaciones de aceptación

**Files:**
- Create: `check_nota_ciberseguridad.py`

**Interfaces:**
- Produces: `python3 check_nota_ciberseguridad.py . all`, con salida `OK <suite>` o `FALTA <detalle>` y código de salida no cero al fallar.

- [ ] **Step 1: Añadir suites `page`, `assets`, `nav` y `sources`**
- [ ] **Step 2: Ejecutar `python3 check_nota_ciberseguridad.py . page` y confirmar que falla por la página inexistente**
- [ ] **Step 3: Commit** `test: add cybersecurity note acceptance checks`

### Task 2: Construir el artículo estático

**Files:**
- Create: `notas/ciberseguridad-vida-diaria.html`

**Interfaces:**
- Produces: artículo completo con metadatos, JSON-LD `BlogPosting`, navegación, contenido, fuentes, créditos y CTA.

- [ ] **Step 1: Crear cabecera SEO y datos estructurados**
- [ ] **Step 2: Escribir el artículo con las cinco amenazas y la guía por perfil**
- [ ] **Step 3: Añadir barra de compartir accesible y CTA hacia contacto**
- [ ] **Step 4: Añadir fuentes enlazadas a CONDUSEF, INCIBE, ESET, SSC CDMX, Instructure, Sophos, Bitdefender, FTC y McAfee**
- [ ] **Step 5: Verificar `page`, `sources` y `python3 check_html.py .`**
- [ ] **Step 6: Commit** `feat: publish daily cybersecurity note`

### Task 3: Añadir imágenes y créditos

**Files:**
- Create: `img/notas/innova-clickfix-commons.png`
- Create: `img/notas/innova-sms-phishing-commons.jpg`
- Create: `img/notas/innova-falsa-alerta-commons.jpg`
- Modify: `notas/ciberseguridad-vida-diaria.html`

- [ ] **Step 1: Copiar los tres recursos descargados desde Wikimedia Commons**
- [ ] **Step 2: Añadir créditos visibles y enlaces a las páginas de licencia**
- [ ] **Step 3: Verificar `assets` y las dimensiones/alt de cada imagen**
- [ ] **Step 4: Commit** `docs: add licensed cybersecurity note imagery`

### Task 4: Estilos editoriales y responsive

**Files:**
- Modify: `css/style.css`

- [ ] **Step 1: Añadir bloque scoped `.nota-*` usando tokens existentes**
- [ ] **Step 2: Implementar layout editorial, tabla responsive, focus-visible y reduced motion**
- [ ] **Step 3: Verificar contraste y `python3 check_html.py .`**
- [ ] **Step 4: Commit** `style: add editorial cybersecurity note layout`

### Task 5: Navegación y sitemap

**Files:**
- Modify: `capacitaciones.html`
- Modify: `cursos.html`
- Modify: `contacto.html`
- Modify: `proyectos.html`
- Modify: `sitemap.xml`

- [ ] **Step 1: Añadir `Notas` al nav y footer de las cuatro páginas estáticas ES**
- [ ] **Step 2: Añadir la URL de la nota al sitemap sin crear hreflang inexistentes**
- [ ] **Step 3: Verificar `nav`, `all` y el alcance de archivos modificados**
- [ ] **Step 4: Commit** `feat: link cybersecurity note from Spanish site navigation`

### Task 6: Verificación visual y accesible

- [ ] **Step 1: Servir el sitio estático y capturar la nota en 1440 px y 390 px**
- [ ] **Step 2: Revisar visualmente jerarquía, desborde, imágenes y CTA**
- [ ] **Step 3: Hacer recorrido de teclado y ejecutar auditoría de accesibilidad disponible**
- [ ] **Step 4: Ejecutar `python3 check_nota_ciberseguridad.py . all` y `python3 check_html.py .`**

