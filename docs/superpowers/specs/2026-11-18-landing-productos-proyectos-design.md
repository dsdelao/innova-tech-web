# Diseño — Landing de productos y proyectos

Fecha: 2026-11-18 · Estado: aprobada la estructura en conversación; pendiente de aprobación de este documento.

## 1. Intención y por qué

Hoy el sitio responde "¿qué proyectos hemos hecho?" con seis casos mezclados en la home y en `proyectos.html`: obras para clientes y herramientas propias conviven en la misma lista. El visitante que no nos conoce no puede responder "¿qué tienen ustedes y qué han entregado?" sin reconstruir la diferencia por su cuenta.

Esta página separa las dos cosas:

- **Productos propios**: herramientas de INNOVA-TECH que se pueden usar hoy, con enlace real o explicación honesta de cómo funcionan.
- **Proyectos de clientes**: sistemas entregados y en operación, con enlace al sistema real.

La audiencia es un directivo de PyME o institución mexicana que no nos conoce, es *problem/solution-aware* y quiere ver evidencia antes de aceptar una llamada. La conversión no es "probar la herramienta": es **Agenda tu diagnóstico gratis**.

## 2. Metas

- Una página nueva en español dentro del sitio existente con tres zonas: hero, dos bloques separados y cierre de conversión.
- Que cada tarjeta tenga una acción inequívoca y válida, o diga explícitamente que no hay acceso público.
- Que el visitante pueda pasar de "¿qué es esto?" a una llamada de diagnóstico sin cambiar de CTA.
- Que la intención de Telegram y la intención de diagnóstico queden medidas en GA4.

## 3. No metas

- No reemplazar la home ni `proyectos.html`.
- No traducir esta página a `en/`, `ru/` ni `zh/` en esta entrega.
- No crear, migrar ni modificar los productos enlazados.
- No publicar backends, paneles ni credenciales.
- No meter un formulario nuevo: se reutiliza `form.php` y el Calendly existente.

## 4. Anti-objetivos (esto sería un fracaso aunque funcione)

- Inventar cifras, clientes, precios, porcentajes o promesas.
- Varias CTAs de igual peso compitiendo por la atención.
- Tarjetas con acciones muertas, enlaces a `401`, o botones que prometan acceso que no existe.
- Presentar como "proyecto de cliente" algo que es producto propio, o viceversa.
- Mostrar nombres internos de infraestructura como si fueran marca.

## 5. Restricciones

- **Copy**: español de México, trato de "tú". Únicas cifras verificables: `1998` y `15`. Regla completa en `/opt/opencode-knowledge/01-proyectos/sitio-innova-tech-copy.md`.
- **Stack**: HTML y CSS estáticos, sin build step para esta página. Cero JS obligatorio para leer el contenido.
- **Diseño**: `DESIGN.md` del repo es la fuente de verdad. Si contradice una pantalla existente, gana `DESIGN.md` (ver `AGENTS.md`). Ojo: el wireframe aprobado es una estructura de contenido, no una autorización para "hero + card grid" genérico prohibido en `DESIGN.md` §5.1.
- **Navegación y footer**: se usan los patrones ya unificados del sitio.
- **Medición**: GA4 `G-GWN8LD8PZK`; `js/analytics-events.js` ya emite `calendly_click`, `whatsapp_click`, `email_click`, `phone_click`; `generate_lead` y `chatbot_handoff` ya existen.
- **Formularios**: `form.php` exige `t` con más de 3 s y `website` vacío; límite de 5 envíos/hora por IP.
- **Verificación**: `python3 check_html.py .` debe seguir pasando; además revisar enlaces y ausencia de cifras prohibidas.

## 6. Decisiones tomadas

### 6.1 Página y descubribilidad

- Ruta nueva: `/productos.html` (raíz ES). No se toca `/landing/`, que hoy es redirección a `/`.
- Añadir "Productos" al nav y al footer de las páginas en español, apuntando a `/productos.html`. Decisión del autor: no se añade a `en/`, `ru/` ni `zh/` porque no hay traducción de la página destino.
- Añadir un enlace cruzado desde `proyectos.html` hacia `productos.html` y viceversa para explicar la separación. `proyectos.html` conserva sus seis casos detallados; no se borra ninguno.
- Añadir la URL al `sitemap.xml`.
- Sin versión `en/`, `ru/` ni `zh/`. Decisión del autor: esta página no lleva selector de idioma, para no ofrecer enlaces a traducciones inexistentes.
- Decisión del autor: esta página no carga el widget `asistente-innova.js`. La conversión es una sola y el widget añadiría una segunda entrada conversacional que compite con la CTA.

### 6.2 Estructura aprobada por el cliente

```text
HERO
// PRODUCTOS Y PROYECTOS
Lo que construimos y sigue operando
[Agenda tu diagnóstico gratis]   Ver productos ↓ · Ver proyectos ↓

BLOQUE A — PRODUCTOS PROPIOS
11 tarjetas, cada una con QUÉ ES + CÓMO FUNCIONA cuando no es obvio,
y una acción o la nota "sin acceso público".

BLOQUE B — PROYECTOS DE CLIENTES
ID UPM · SCG UPM · Mundial 2026 → Ver en vivo

CIERRE
¿Quieres algo así en tu organización?
[Agenda tu diagnóstico gratis]   Escríbenos →
```

La CTA dominante es la misma en hero y cierre: **Agenda tu diagnóstico gratis** (Calendly). "Ver productos", "Ver proyectos" y "Escríbenos" son ayudas de navegación; las acciones de cada tarjeta son acciones de producto, no CTAs de conversión.

### 6.3 Inventario y enlaces

| Tarjeta | Texto de acción | Destino |
|---|---|---|
| Maya / ODO Guía | Abrir ODO Guía | `https://maya.innova-tech.com.mx` |
| QR | Abrir generador | `https://qr.innova-tech.com.mx` |
| Pedidos Express | Ver demo | `https://px.innova-tech.com.mx/tacos-demo` |
| Conecta | Ver cómo funciona | `https://wifi.innova-tech.com.mx` |
| Archviz | Ver en vivo | `https://ar.innova-tech.com.mx` |
| Cursos | Ver cursos | `https://cursos.innova-tech.com.mx/course/view.php?id=2` |
| INNOVA IA | Ver en vivo | `https://chat.innova-tech.com.mx` |
| FerrePOS | Ver en vivo | `https://ferrepos.innova-tech.com.mx` |
| Jarvis | Sin acción | Sin acceso público; solo "qué es" y "cómo funciona" |
| InnovaBot | Probar en Telegram | `https://t.me/StarsTij_Bot?start=web_productos` |
| TeleAlert | Sin acción | Sin acceso directo; solo "qué es" y "cómo funciona" |
| ID UPM | Ver en vivo | `https://id.upm.edu.mx/social/` |
| SCG UPM | Ver en vivo | `https://scg.upm.edu.mx` |
| Mundial 2026 | Ver en vivo | `https://mundial2026.upm.edu.mx` |

No se enlaza `liga.innova-tech.com.mx` (backend Supabase de Kappa³, `401`), `api.innova-tech.com.mx` (backend de ODO) ni `jarvis.innova-tech.com.mx` (`401`).

Decisión del autor: los enlaces "Ver en vivo" que hoy terminan en muro de acceso (ID UPM, SCG UPM, INNOVA IA y FerrePOS) se conservan igual que en `proyectos.html`, siguiendo el precedente ya documentado. El texto accesible debe nombrar el destino y la nota visible puede avisar de que el sistema puede pedir acceso.

### 6.4 Nombres y mensajes por producto

Los hechos de esta sección salen de la documentación del proyecto y de las páginas verificadas en vivo. No se amplían con cifras ni capacidades no documentadas.

- **Maya / ODO Guía**: directorio regional con asistente IA. Cómo funciona: haces preguntas en lenguaje natural y el asistente responde usando el directorio y los documentos de la región. Es una PWA.
- **QR**: generador de códigos QR para enlaces, texto, WiFi y contactos; permite ajustar color, estilo y contraste, y descargar en PNG o SVG. El sitio lo presenta como privado y sin marca de agua.
- **Pedidos Express**: catálogo digital que el cliente abre en WhatsApp; el cliente elige productos y la aplicación calcula el total. El sitio lo presenta como "Tu Catálogo Digital en WhatsApp" y sin comisiones por venta.
- **Conecta**: nombre público; no usar "SITALA Conecta". Es un portal cautivo de WiFi para negocios locales: acceso a internet, recargas y promociones de comercios de la zona. La marca "Sitala" se conserva solo como nombre geográfico.
- **Archviz**: permite ver casas en realidad aumentada sobre superficies reales desde el navegador. Cómo funciona: abres un modelo en el celular y lo ubicas en el lugar con la cámara.
- **Cursos**: plataforma de cursos en línea; el primer curso está disponible en Moodle. No se publican precios ni fechas.
- **INNOVA IA**: nombre nuevo aprobado para lo que hoy es Open WebUI. En esta tarjeta: "IA en infraestructura propia. Cómo funciona: haces preguntas y responde usando tus documentos y datos." El hostname `chat.innova-tech.com.mx` no cambia. Decisión del cliente (2026-11-18): el renombre se limita a esta página; el resto del sitio conserva el nombre actual.
- **FerrePOS**: punto de venta para ferretería: catálogo, caja e inventario.
- **Jarvis**: solo informativo. "Qué es: asistente operativo de INNOVA-TECH. Cómo funciona: se conecta a nuestros sistemas y responde con contexto de la organización. Uso interno, sin acceso público." Sin botón.
- **InnovaBot**: "IA en Telegram: resume PDF, TXT y URLs. Cómo funciona: envías el archivo o el enlace y te devuelve el resumen en el chat."
- **TeleAlert**: "Avisos a Telegram desde tus sistemas. Cómo funciona: tu sistema llama a la API y el bot publica el aviso." Sin enlace `t.me` ni acceso directo.

Decisión del autor: INNOVA IA, FerrePOS y Jarvis se presentan aquí como productos propios. Los casos con el mismo nombre que sigan en `proyectos.html` se tratan como despliegues históricos/clientes y se conservan sin reescribir en esta entrega; el enlace cruzado de §6.1 evita que se lean como dos clasificaciones distintas.

### 6.5 Telegram

- No existe embed oficial para "chatear con el bot" desde una web. El enlace de InnovaBot es un enlace real con parámetro `?start=web_productos` para atribución.
- Botón con texto visible, área táctil ≥44 px, foco de teclado visible y sin dependencia de JS.
- Telegram es acción secundaria. En México WhatsApp manda; el CTA principal sigue siendo Calendly.
- Añadir `telegram_click` al delegado de `js/analytics-events.js`, con `link_url`, `link_text` y `page_location`, usando el mismo patrón de `calendly_click`.
- Verificar antes de publicar que `https://t.me/StarsTij_Bot?start=web_productos` inicia el bot y que el mensaje de bienvenida corresponde a InnovaBot.

### 6.6 Accesibilidad y contenido

- Un solo `<h1>`. Los encabezados de bloque son `<h2>`; cada tarjeta, `<h3>`.
- Enlaces con texto visible y descriptivo; no "haz clic aquí". Las acciones "Ver en vivo" deben incluir el nombre accesible del destino, p. ej. `aria-label="Ver en vivo: ID UPM"`.
- Las notas "sin acceso público" no son enlaces y deben leerse como texto, no como botón deshabilitado.
- `target="_blank"` solo si se añade `(abre en otra pestaña)` al texto accesible.
- Contraste AA, foco visible, `prefers-reduced-motion`, y ancho tolerante a +35 % de texto aunque esta entrega sea solo ES.

## 7. Lo que queda al constructor

- La traducción visual del wireframe a `DESIGN.md`: composición, componentes, espaciado y motion. Debe evitar el patrón genérico "hero + grid de tarjetas"; la simetría se rompe una vez a propósito.
- El CSS concreto y las clases reutilizables de `css/style.css` / `css/ink-theme.css`.
- El texto final de cada tarjeta, manteniendo las restricciones de §5 y los hechos de §6.4.
- Cómo reflejar el nombre INNOVA IA en los metadatos y el JSON-LD de la página nueva sin romper el validador de HTML; el resto del sitio no se toca.
- Despliegue: la página nueva se publica primero en `dev-web` (192.168.1.64) y no en producción sin aprobación explícita.

## 8. Verificación de aceptación

- `python3 check_html.py .` pasa.
- `/productos.html` carga en dev-web sin JS y muestra los dos bloques separados.
- Los 14 destinos de §6.3 responden como se espera; los tres sin acceso no tienen enlace.
- En la página nueva no aparece "Open WebUI" como nombre de producto, ni "SITALA", ni cifras fuera de `1998` y `15`. El resto del sitio conserva su nombre actual y no se modifica por el renombre.
- Un clic en Calendly emite `calendly_click`; un clic en InnovaBot emite `telegram_click`.
- El nav y el footer enlazan a la nueva página; `sitemap.xml` la incluye.
- Revisión visual final con la rúbrica de `reviewing-interface-quality` y el agente `interface-reviewer`, según `AGENTS.md`.

## 9. Resolución de la revisión

- **Cliente (2026-11-18)**: el renombre a INNOVA IA aplica solo a la página nueva. No se modifican `index.html`, `proyectos.html`, `landing-src/`, las versiones `en/`, `ru/`, `zh/`, los footers ni el JSON-LD existente por este concepto. No hace falta un build de la landing.
- **Decisiones del autor del documento, verificables en el texto**: enlace "Productos" solo en las páginas en español; sin selector de idioma en la página nueva; sin widget `asistente-innova.js`; enlaces "Ver en vivo" con muro de acceso se conservan como en `proyectos.html`; INNOVA IA, FerrePOS y Jarvis se clasifican como productos propios y los casos equivalentes de `proyectos.html` se dejan intactos.
