# Landing Rocketbot por IAC: marcadores pendientes

Abre la página con `?revision` al final de la URL (por ejemplo `index.html?revision`) para ver resaltado en rojo cada elemento pendiente. En el código, cada uno lleva un comentario `<!-- [MARCADOR] -->` y el atributo `data-tbc`.

## Logos y activos de marca

| Marcador | Dónde | Qué falta |
|---|---|---|
| `[LOGO IAC SVG]` | Menú y footer | Hoy es un logotipo tipográfico provisional (IAC + triángulo ámbar). |
| `[LOGO ROCKETBOT]` | Menú | Hoy es texto. Usar el logo en monocromo blanco. |
| `[LOGO OFICIAL]` Protección | Casos de éxito | Cambiar el nombre por `<img>`. Requiere autorización del cliente. |
| `[LOGO OFICIAL]` Aciturri | Casos de éxito | Ídem. |
| `[LOGO OFICIAL]` Hospital Pablo Tobón Uribe | Casos de éxito | Ídem. |
| Clientes no nombrados | Casos de éxito | Conciliación bancaria, retail y e-commerce llevan un ícono de sector y el rótulo "Cliente confidencial", porque Rocketbot no publica sus nombres. |
| Franja de marcas | Casos de éxito | Samsung, Ricoh, BDO, Lockton, Juan Valdez y Agrosuper usan los logos subidos a iaclatam.com. **Falta el logo de Protección**, que hoy va como texto. |
| `[SI APLICAN]` sellos de certificación | Footer (oculto) | |

## [CONFIRMAR]

| Marcador | Dónde | Qué falta |
|---|---|---|
| `[CONFIRMAR CON ROCKETBOT]` | Preguntas · "¿Es seguro?" | Hosting, cifrado, opción on-premise y certificaciones. |
| `[CONFIRMAR CON EL EQUIPO TÉCNICO]` | Preguntas · "¿Cuánto tarda el primer robot?" | Rango de plazo. |
| `[CONFIRMAR ALCANCE]` | Preguntas · UiPath, Automation Anywhere y Power Automate | Que el Orchestrator coordine procesos de esas plataformas. |
| `[CONFIRMAR CONDICIONES]` | Preguntas · Empresa mediana | Planes para la mediana empresa. |
| `[CONFIRMAR]` URL canónica | `<head>` | `https://iaclatam.com/servicios/rocketbot/` |
| `[CONFIRMAR]` política de datos | Formulario | URL de la política de tratamiento de datos (Ley 1581 de 2012). |
| "Modelo operativo AAO" | Metodología · Estrategia | Texto entregado por IAC. Confirmar que la sigla se entiende o explicarla. |

## [VERIFICAR VIGENCIA]

- Franja de cifras: 4,7/5 en Gartner Peer Insights (137 reseñas, oct. 2025).
- Casos de éxito: Aciturri, 17.000 h/año (Forbes Perú, 2022).

## [PENDIENTE]

| Marcador | Dónde | Qué falta |
|---|---|---|
| ID de GA4 | `<head>`, snippet comentado | Eventos ya conectados: `cta_hero_click`, `industria_tab`, `calculadora_uso`, `form_start`, `form_submit`, `whatsapp_click`, `scroll_75`, `demo_repetir`. |
| ID del píxel de Meta | `<head>`, snippet comentado | Eventos `ViewContent` y `Lead` ya conectados. |
| og:image | `<head>` | Imagen 1200×630 con marca IAC. |

## Elementor

- **Código:** `elementor-rocketbot.html` se pega en un widget **HTML** de Elementor. Se genera desde `index.html` con `python3 build-elementor.py`: no se edita a mano.
- **Aislamiento del tema:** todo va dentro de `#iac-rb`, las clases llevan el prefijo `irb-` y las animaciones `irb-`, para no chocar con el tema.
- **Contenido:** la landing ya no tiene menú, formulario, cierre ni footer. Usa la cabecera y el pie del sitio.
- **CTA del hero y de la calculadora:** si la página tiene un elemento con ID CSS `diagnostico` (por ejemplo, un formulario de Elementor), bajan hasta él. Si no existe, abren WhatsApp con un mensaje prellenado. La calculadora incluye el cálculo en ese mensaje.
- **WhatsApp:** la landing ya no trae botón propio; usa el del sitio.
- **Animaciones:** se mantienen aunque el equipo del visitante tenga desactivados los efectos de animación. El script lleva `data-no-optimize`, `data-no-defer`, `data-cfasync="false"` y `nowprocket` para que LiteSpeed, WP Rocket o Cloudflare no lo retrasen.
- **GA4 y Meta:** el código del widget no carga GA4 ni el píxel de Meta, porque eso lo hace el sitio (GTM o un plugin). Los eventos se envían a `gtag` o `dataLayer` si existen.
- **Schema JSON-LD:** va incluido. Si Yoast o Rank Math ya publican el de la organización, puede quedar duplicado.

## Datos ilustrativos (rotulados en la página)

- Hero: tareas de los robots y "1.284 horas devueltas" ("Simulación" / "Dato ilustrativo").
- Bloque 1: simulación de 40 facturas: a mano termina hacia las 12:00 y con un robot a las 08:20 ("Ejemplo ilustrativo").
- Bloque 3: visuales de cada capacidad ("Visuales ilustrativos").
- Bloque 4: escenas y tareas por industria ("Simulación").
- Calculadora: valores iniciales (COP 35.000 · USD 9 · MXN 170 por hora, 48 semanas).

## Escala tipográfica

Montserrat es la única tipografía de la página, también en datos, horas y contadores (con cifras tabulares para que no salten al animarse).

| Elemento | Tamaño |
|---|---|
| Título de bloque (H3) | 33 px (26 px en móvil) |
| Frase SEO sobre el título (H2) | 13 px |
| Títulos secundarios (H4) | 17 px |
| Texto interno | 14 px |
| H1 del hero | 46 px (3 líneas en escritorio) |

## Versiones por país

`python3 build-country.py` genera, a partir de `index.html`:

| País | Página completa | Código Elementor |
|---|---|---|
| Colombia | `index-co.html` | `elementor-rocketbot-co.html` |
| Ecuador | `index-ec.html` | `elementor-rocketbot-ec.html` |
| México | `index-mx.html` | `elementor-rocketbot-mx.html` |

Qué cambia en cada una:
- **Textos de ubicación:** frase del hero, título SEO, respuesta "¿Qué es Rocketbot?" y país del schema.
- **Idioma del documento y formato de cifras:** `es-EC` usa punto de miles; `es-MX` usa coma de miles (1,284).
- **Identificación tributaria en los ejemplos:** RUC en Ecuador y RFC en México, en lugar de NIT.
- **Tipo de sociedad en los ejemplos:** S.A. y Cía. Ltda. en Ecuador; S.A. de C.V. y S. de R.L. en México.
- **México:** las facturas de los ejemplos aparecen como CFDI.
- **Calculadora:** Ecuador solo en USD (ejemplo: USD 6 por hora). México en MXN por defecto, con opción USD (ejemplo: MXN 170 por hora).

Pendiente por país:
- Decidido: las tres versiones usan el mismo WhatsApp, +57 313 623 4082.
- `[CONFIRMAR]` URL de publicación de cada país.
- `[CONFIRMAR]` costo hora de ejemplo de la calculadora en cada país.

Cualquier cambio de diseño o contenido se hace en `index.html` y luego se corren `build-elementor.py` y `build-country.py`, para que las tres versiones queden iguales.


### Colombia
- **Botón del hero:** "Agenda una asesoría", que siempre enlaza a la sección con ID CSS `agendar` (nunca a WhatsApp). Esa sección debe existir en la página.
- **Textos por industria con contexto colombiano:** PQR, CRC y SIC en telecomunicaciones; SOAT y Superfinanciera en seguros; días sin IVA, derecho de retracto y factura electrónica DIAN en retail; comercio exterior y agencias de aduanas en manufactura; retenciones y retención en garantía en construcción.
- **Calculadora:** COP por defecto, con opción USD.
- **Publicación:** usar `elementor-rocketbot-co.html` para la página de Colombia. `elementor-rocketbot.html` es la versión base, sin país.

### Ecuador
- **Botón del hero:** "Agenda una asesoría", que siempre enlaza a la sección con ID CSS `agendar` (nunca a WhatsApp). Esa sección debe existir en la página.
- **Textos por industria con contexto ecuatoriano:**
  - **Telecomunicaciones:** reclamos dentro de los plazos de ARCOTEL; recaudos con bancos, cooperativas y puntos de pago.
  - **Seguros:** pólizas de vehículos, vida y asistencia médica; reembolsos médicos; Superintendencia de Compañías.
  - **Retail:** Black Friday, temporada escolar y diciembre; comprobantes electrónicos y notas de crédito con el SRI.
  - **Manufactura:** comercio exterior, contenedores en puerto y declaraciones en ECUAPASS. El flujo animado termina en "Aduana · ECUAPASS".
  - **Construcción:** guías de remisión, bodega, retenciones y planillas de avance con fiscalización.
- **Bloque 1 y panel del hero:** reportes del SRI, comprobantes electrónicos y retenciones.
- **Calculadora:** solo USD.

### México
- **Título del hero:** "Tu equipo no fue contratado para capturar datos. Pero se le va el día en eso." En toda la página se usa "capturar" en lugar de "digitar".
- **Botón del hero:** "Agenda una asesoría", que siempre enlaza a la sección con ID CSS `agendar` (nunca a WhatsApp). Esa sección debe existir en la página.
- **Textos por industria con contexto mexicano:**
  - **Telecomunicaciones:** quejas ante Profeco; pagos en bancos y tiendas de conveniencia.
  - **Seguros:** autos, vida y gastos médicos mayores; dictamen de siniestros; reportes a la CNSF.
  - **Retail:** Buen Fin, Hot Sale y diciembre; CFDI de ingreso y de egreso con el SAT.
  - **Manufactura:** pedimentos, agentes aduanales, VUCEM, IMMEX y Carta Porte. El flujo animado termina en "Aduana · Pedimento".
  - **Construcción:** CFDI, complementos de pago, estimaciones de obra y registro REPSE de subcontratistas.
- **Bloque 1:** CFDI del SAT y complementos de pago.
- **Calculadora:** MXN por defecto, con opción USD.

