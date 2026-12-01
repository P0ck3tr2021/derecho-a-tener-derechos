# ==================================================
# BAJO LA PIEL
# Juego educativo sobre derechos para tatuadores
# Basado en la serie "Derechos. Son tuyos. Defiéndelos."
# de Espacios Abiertos y el Centro de Periodismo Investigativo
#
# TODO EL JUEGO VIVE EN ESTE ÚNICO ARCHIVO (app.py).
# Opcional: una carpeta "imagenes" al lado de app.py con tus ilustraciones y logos.
# ==================================================
import base64
import hashlib
import html as html_lib
import io
import os
import shutil
import tempfile

import streamlit as st
import streamlit.components.v1 as components
from PIL import Image, ImageOps

# --------------------------------------------------
# 1. Configuración general
# --------------------------------------------------
st.set_page_config(
    page_title="Bajo la piel",
    page_icon="🖋️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

URL_PROYECTO = "https://espaciosabiertos.org/derecho-a-tener-derechos-2/"
URL_APP = ""  # Pega aquí el enlace de tu app cuando ya lo tengas
TOTAL = 7
MODO_CALIBRACION = False  # Pon True para ver x, y al tocar tus ilustraciones y ubicar los objetos

# Tus ilustraciones y logos (opcional) van en la carpeta "imagenes", junto a app.py:
#   exterior_shop.png, escena_1.png ... escena_7.png, logo_1.png ... logo_7.png
BASE = os.path.dirname(os.path.abspath(__file__))
CARPETA_IMG = os.path.join(BASE, "imagenes")

# --------------------------------------------------
# 2. Contenido (separado del diseño)
# Cada derecho tiene: escena, 3 pistas, decisión y "conoce el derecho"
# Imágenes esperadas en la carpeta imagenes/:
#   exterior_shop.png, escena_1.png ... escena_7.png, logo_1.png ... logo_7.png
# --------------------------------------------------
DERECHOS = [
    {
        "nombre": "Derecho a tener derechos",
        "icono": "⚖️",
        "acento": "#7A1F2B",
        "fondo": "#FBECEE",
        "escena": (
            "Un hombre sin hogar entra al estudio a preguntar por un tatuaje "
            "conmemorativo. El encargado le dice que «gente como él no tiene "
            "derecho a nada» y le pide que salga."
        ),
        "alt": (
            "Ilustración de la recepción de un tattoo shop: un hombre con "
            "mochila está frente al mostrador mientras el encargado señala la puerta."
        ),
        "pistas": [
            ("🔍", "¿Qué está pasando?",
             "Al cliente se le niega un trato digno por su situación social, "
             "sin siquiera escuchar lo que necesita."),
            ("👥", "¿Quién se afecta?",
             "El cliente, de forma directa. También quienes presencian la escena "
             "y aprenden que algunas personas valen menos."),
            ("⚖️", "¿Qué derecho está en juego?",
             "El derecho a tener derechos: nadie deja de ser sujeto de derechos "
             "por su condición social, política o ideológica."),
        ],
        "pregunta": "Estás en la sala de espera y ves lo que ocurre. ¿Qué haces?",
        "opciones": [
            ("Me quedo en silencio para no meterme en problemas.", False,
             "Se entiende el temor, pero el silencio deja al cliente solo. "
             "Hay formas seguras de apoyar sin confrontar."),
            ("Le hablo al cliente con respeto y le digo al encargado que toda "
             "persona merece ser escuchada.", True,
             "Reconoces a la persona como alguien con derechos y cuestionas el "
             "trato sin agredir."),
            ("Me río con el encargado para evitar tensión.", False,
             "La burla refuerza la idea de que unas personas valen menos que otras."),
        ],
        "explicacion": (
            "El derecho a tener derechos es el primero porque permite reclamar "
            "todos los demás. Nadie lo pierde por su condición social, política "
            "o ideológica."
        ),
        "resumen": (
            "Todas las personas tienen derecho a tener derechos. Esta idea, que se "
            "atribuye a Hannah Arendt, sostiene que nadie debe quedar fuera de la "
            "protección de la ley, y es la base para reclamar todos los demás derechos."
        ),
        "video": "rMizWVmnEZA",
        "pdf": "https://espaciosabiertos.org/wp-content/uploads/Derecho-FINAL.pdf",
        "pdf_bn": "https://espaciosabiertos.org/wp-content/uploads/EA-DERECHOS-01-Derechos-BW.pdf",
    },
    {
        "nombre": "Derecho a la educación",
        "icono": "📚",
        "acento": "#1F4E79",
        "fondo": "#E8F1FB",
        "escena": (
            "Una tatuadora sorda quiere tomar el curso obligatorio de "
            "bioseguridad, pero quien lo ofrece no tiene intérprete ni "
            "materiales accesibles."
        ),
        "alt": (
            "Ilustración en el tattoo shop: una tatuadora muestra el folleto de "
            "un curso a sus compañeros; una nota en la pared dice que no hay "
            "intérprete disponible."
        ),
        "pistas": [
            ("🔍", "¿Qué está pasando?",
             "Una barrera de acceso: el curso existe, pero no está pensado para "
             "todas las personas. Sin él, ella no puede ejercer su oficio."),
            ("👥", "¿Quién se afecta?",
             "La tatuadora y cualquier estudiante con necesidades especiales "
             "que quede fuera de la oferta educativa."),
            ("⚖️", "¿Qué derecho está en juego?",
             "El derecho a la educación, que debe reconocer la diversidad y las "
             "necesidades especiales de cada estudiante."),
        ],
        "pregunta": "Eres compañera o compañero de trabajo. ¿Qué haces?",
        "opciones": [
            ("Le sugiero que busque un oficio más fácil.", False,
             "Eso traslada la responsabilidad a ella en vez de corregir la barrera."),
            ("La ayudo a pedir por escrito un intérprete y materiales accesibles, "
             "y apoyo su reclamo.", True,
             "Exiges que la educación se adapte a las personas, no al revés."),
            ("Le digo que espere a que algún día lo arreglen.", False,
             "Esperar sin actuar deja la barrera intacta y la deja sin oportunidades."),
        ],
        "explicacion": (
            "La educación debe atender las necesidades de cada estudiante y "
            "ofrecerse sin discriminación. La barrera la pone el sistema, no la persona."
        ),
        "resumen": (
            "La Constitución de Puerto Rico reconoce una educación pública, gratuita "
            "y sin sectarismo, que busque el desarrollo pleno de la persona, que "
            "respete la diversidad y las necesidades especiales y que se ofrezca "
            "sin discriminación."
        ),
        "video": "fMN7G4piQV0",
        "pdf": "https://espaciosabiertos.org/wp-content/uploads/Educacion-FINAL.pdf",
        "pdf_bn": "https://espaciosabiertos.org/wp-content/uploads/EA-DERECHOS-02-Educacion-BW.pdf",
    },
    {
        "nombre": "Derecho al acceso a la información",
        "icono": "📰",
        "acento": "#5B3F8C",
        "fondo": "#F1ECFA",
        "escena": (
            "Un grupo de tatuadores pide por escrito a una agencia pública los "
            "requisitos y costos de las nuevas licencias para estudios. Pasan "
            "semanas y nadie les responde."
        ),
        "alt": (
            "Ilustración: en la pared del shop hay un tablón con cartas sin "
            "respuesta y varios tatuadores revisan sus correos con gesto de preocupación."
        ),
        "pistas": [
            ("🔍", "¿Qué está pasando?",
             "Se solicita información pública y la agencia no responde. Sin datos, "
             "el gremio no sabe qué debe cumplir."),
            ("👥", "¿Quién se afecta?",
             "Todos los estudios, en especial los pequeños, que no pueden "
             "planificar ni cumplir con lo que no conocen."),
            ("⚖️", "¿Qué derecho está en juego?",
             "El acceso a la información: el Gobierno debe actuar con transparencia."),
        ],
        "pregunta": "Tu estudio necesita esa información para abrir. ¿Qué haces?",
        "opciones": [
            ("Adivino los requisitos y abro de todas formas.", False,
             "Te expones a multas y problemas por falta de datos claros."),
            ("Repito la solicitud por escrito, guardo copia y me uno a otros "
             "tatuadores para exigir respuesta.", True,
             "Documentar y organizarse fortalece el reclamo."),
            ("Dejo de insistir; seguro no me van a contestar.", False,
             "Rendirse deja el silencio como respuesta y a ti sin información."),
        ],
        "explicacion": (
            "Tienes derecho a conocer la información pública que afecta tu vida "
            "y tu trabajo. Documentar y organizarse fortalece el reclamo."
        ),
        "resumen": (
            "El Gobierno debe actuar con transparencia. Tener acceso a la "
            "información pública permite conocer cómo se usan los fondos, evaluar "
            "a quienes gobiernan y participar con criterio en las decisiones."
        ),
        "video": "1ZD-S44Y36E",
        "pdf": "https://espaciosabiertos.org/wp-content/uploads/Informacion-FINAL.pdf",
        "pdf_bn": "https://espaciosabiertos.org/wp-content/uploads/EA-DERECHOS-03-Informacion-BW.pdf",
    },
    {
        "nombre": "Derecho a la participación política",
        "icono": "🗣️",
        "acento": "#8A4B00",
        "fondo": "#FFF1E0",
        "escena": (
            "El Gobierno prepara nuevas reglas para los estudios de tatuajes, "
            "pero no ha invitado a los tatuadores a opinar."
        ),
        "alt": (
            "Ilustración: un afiche en la vitrina del shop anuncia una vista "
            "pública mientras dos tatuadores discuten si vale la pena ir."
        ),
        "pistas": [
            ("🔍", "¿Qué está pasando?",
             "Se toman decisiones sobre un gremio sin escuchar su experiencia."),
            ("👥", "¿Quién se afecta?",
             "Tatuadores y clientes, que viven las reglas aunque no participaron "
             "en crearlas."),
            ("⚖️", "¿Qué derecho está en juego?",
             "La participación política: no es solo votar, es que las voces de los "
             "grupos afectados se consideren con seriedad."),
        ],
        "pregunta": "Hay una vista pública la próxima semana. ¿Qué haces?",
        "opciones": [
            ("Me quejo en redes sociales y nada más.", False,
             "Expresarte es válido, pero hay espacios formales donde tu voz pesa más."),
            ("Preparo un comentario, convoco a colegas y participo en la vista pública.",
             True,
             "Participas de forma organizada en la decisión que te afecta."),
            ("Espero a que otro gremio lo haga por mí.", False,
             "Si no participas, tu experiencia no se toma en cuenta."),
        ],
        "explicacion": (
            "Participar es proponer, opinar y ser escuchado en las decisiones que "
            "te afectan, de forma individual o en conjunto."
        ),
        "resumen": (
            "Participar políticamente es más que votar o pertenecer a un partido. "
            "Es lograr que las voces y propuestas de distintos grupos se tomen en "
            "serio en las decisiones que los afectan."
        ),
        "video": "KL3BpPgW2FY",
        "pdf": "https://espaciosabiertos.org/wp-content/uploads/Opinion-Politica-FINAL.pdf",
        "pdf_bn": "https://espaciosabiertos.org/wp-content/uploads/EA-DERECHOS-04-PartPolitica-BW.pdf",
    },
    {
        "nombre": "Derecho al acceso a la justicia",
        "icono": "🏛️",
        "acento": "#1F6B4F",
        "fondo": "#E6F5EE",
        "escena": (
            "Una tatuadora independiente trabajó meses en un shop y no le pagaron "
            "lo acordado. Cree que reclamar no vale la pena porque no puede "
            "pagar un abogado."
        ),
        "alt": (
            "Ilustración: una tatuadora sentada en el mostrador del shop con "
            "papeles y mensajes sin responder en su teléfono."
        ),
        "pistas": [
            ("🔍", "¿Qué está pasando?",
             "Hay un incumplimiento, pero ella siente que reclamar es imposible "
             "por su situación económica."),
            ("👥", "¿Quién se afecta?",
             "Ella y cualquier persona que renuncie a un reclamo justo por falta "
             "de recursos."),
            ("⚖️", "¿Qué derecho está en juego?",
             "El acceso a la justicia: las herramientas legales deben estar "
             "disponibles en igualdad de condiciones."),
        ],
        "pregunta": "Ella te cuenta lo que pasó. ¿Qué le recomiendas?",
        "opciones": [
            ("Que lo deje pasar; los reclamos son complicados.", False,
             "Renunciar al reclamo deja el incumplimiento sin consecuencias."),
            ("Que reúna evidencia (mensajes, acuerdos, fotos) y busque orientación "
             "legal gratuita o de organizaciones.", True,
             "Ordenas la evidencia y buscas apoyo para usar las vías legales."),
            ("Que se presente al shop a amenazar al dueño.", False,
             "La confrontación puede empeorar la situación y debilitar su reclamo."),
        ],
        "explicacion": (
            "No poder pagar un abogado no debe cerrar la puerta a la justicia. "
            "Reunir evidencia y buscar apoyo ayuda a reclamar por vías legales."
        ),
        "resumen": (
            "Acceder a la justicia es poder usar tribunales y otros mecanismos "
            "legales en igualdad de condiciones. Sin este derecho, otros derechos "
            "no se pueden exigir."
        ),
        "video": "YurWptHGE5M",
        "pdf": "https://espaciosabiertos.org/wp-content/uploads/Acceso-Justicia-FINAL.pdf",
        "pdf_bn": "https://espaciosabiertos.org/wp-content/uploads/EA-DERECHOS-05-Justicia-BW.pdf",
    },
    {
        "nombre": "Derecho al trabajo",
        "icono": "🛠️",
        "acento": "#8A2D12",
        "fondo": "#FDEBE4",
        "escena": (
            "En un shop se exige trabajar horas extra todas las semanas sin paga, "
            "y el área de esterilización casi no tiene ventilación ni equipo "
            "de protección."
        ),
        "alt": (
            "Ilustración: un reloj marca la medianoche en el shop mientras un "
            "tatuador agotado limpia equipo en un cuarto pequeño y sin ventilación."
        ),
        "pistas": [
            ("🔍", "¿Qué está pasando?",
             "Condiciones injustas: trabajo sin compensación y riesgos de seguridad."),
            ("👥", "¿Quién se afecta?",
             "Los tatuadores del shop y también los clientes, si el equipo no "
             "se maneja bien."),
            ("⚖️", "¿Qué derecho está en juego?",
             "El derecho al trabajo: paga digna, ambiente seguro y libre de "
             "discriminación, y derecho a organizarse."),
        ],
        "pregunta": "Eres parte del equipo. ¿Qué haces?",
        "opciones": [
            ("Acepto todo para no perder el empleo.", False,
             "Aceptar sin más mantiene las condiciones injustas."),
            ("Documento las horas y condiciones, converso con mis compañeros y "
             "buscamos orientación para reclamar juntos.", True,
             "Reclamar en grupo y con evidencia da más fuerza al reclamo."),
            ("Renuncio sin decir nada a nadie.", False,
             "Es una decisión personal posible, pero el problema queda igual "
             "para quienes se quedan."),
        ],
        "explicacion": (
            "El derecho al trabajo incluye paga justa, condiciones seguras y "
            "organizarse para defender intereses. Muchas protecciones actuales "
            "nacieron de luchas colectivas."
        ),
        "resumen": (
            "Incluye elegir libremente un trabajo, recibir paga digna, trabajar en "
            "un ambiente seguro y sin discriminación, y organizarse para defender "
            "los intereses de quienes trabajan."
        ),
        "video": "p4gJn6G36VM",
        "pdf": "https://espaciosabiertos.org/wp-content/uploads/Trabajo-FINAL.pdf",
        "pdf_bn": "https://espaciosabiertos.org/wp-content/uploads/EA-DERECHOS-06-Trabajo-BW.pdf",
    },
    {
        "nombre": "Derecho a la dignidad",
        "icono": "🤝",
        "acento": "#8A1C5C",
        "fondo": "#FBE9F3",
        "escena": (
            "Un cliente se burla del acento y de la apariencia de una tatuadora "
            "mientras ella trabaja. El dueño dice: «el cliente siempre tiene "
            "la razón»."
        ),
        "alt": (
            "Ilustración: una tatuadora trabaja mientras un cliente sonríe con "
            "burla; al fondo, el dueño encoge los hombros."
        ),
        "pistas": [
            ("🔍", "¿Qué está pasando?",
             "Se normaliza un trato humillante hacia una persona por su forma de ser."),
            ("👥", "¿Quién se afecta?",
             "La tatuadora y el ambiente de todo el shop."),
            ("⚖️", "¿Qué derecho está en juego?",
             "La dignidad: el valor de toda persona por ser persona, sin "
             "discriminación por apariencia, origen u otras condiciones."),
        ],
        "pregunta": "Estás en el shop y ves la escena. ¿Qué haces?",
        "opciones": [
            ("Me río para que el cliente no se incomode.", False,
             "La risa legitima la burla y deja sola a tu compañera."),
            ("Pongo un límite al cliente, apoyo a mi compañera y propongo una "
             "política de trato respetuoso en el shop.", True,
             "Defiendes la dignidad de tu compañera y cambias la regla del lugar."),
            ("No digo nada; no es mi problema.", False,
             "La indiferencia también sostiene el maltrato."),
        ],
        "explicacion": (
            "La dignidad se respeta cuando se valora por igual a las personas. "
            "Un trato respetuoso es parte del servicio, no un favor."
        ),
        "resumen": (
            "La dignidad es el valor que tiene toda persona por ser persona. Exige "
            "trato igual y respetuoso, celebra la diversidad y abre la puerta a otros "
            "derechos como la salud, la educación y la vivienda."
        ),
        "video": "yTGCsf9OpmA",
        "pdf": "https://espaciosabiertos.org/wp-content/uploads/Dignidad-FINAL.pdf",
        "pdf_bn": "https://espaciosabiertos.org/wp-content/uploads/EA-DERECHOS-07-Dignidad-BW.pdf",
    },
]

# --------------------------------------------------
# 2b. Objetos interactivos (hotspots) de cada escena
# Formato: (nombre del objeto, x %, y %, radio %, dibujo provisional)
#   x, y  = centro del objeto, en porcentaje del ancho y alto de la imagen
#   radio = tamaño de la zona, en porcentaje del ancho de la imagen
#   dibujo = icono en tinta que se ve mientras no subas tu ilustración
#            (puerta, mochila, cartel, folleto, persona, nota, sobre, laptop, edificio, megafono,
#             dialogo, microfono, telefono, reloj, mascarilla, cansado, burla, dueno)
# El orden coincide con las 3 pistas: 1) qué pasa, 2) quién se afecta, 3) qué derecho.
# Ajusta x, y con MODO_CALIBRACION = True cuando ya tengas tus ilustraciones.
# --------------------------------------------------
HOTSPOTS = {
    0: [("La puerta", 82, 52, 8, "puerta"), ("La mochila del cliente", 26, 70, 8, "mochila"), ("El cartel de la pared", 50, 24, 8, "cartel")],
    1: [("El folleto del curso", 24, 62, 8, "folleto"), ("La tatuadora", 50, 56, 8, "persona"), ("La nota sin intérprete", 80, 30, 8, "nota")],
    2: [("El tablón de cartas", 22, 34, 8, "sobre"), ("Los tatuadores frente a la laptop", 52, 62, 8, "laptop"), ("El sello de la agencia", 82, 30, 8, "edificio")],
    3: [("El afiche de la vista pública", 22, 34, 8, "megafono"), ("Los dos tatuadores", 52, 62, 8, "dialogo"), ("El micrófono vacío", 82, 52, 8, "microfono")],
    4: [("Los mensajes sin responder", 24, 60, 8, "telefono"), ("La tatuadora", 52, 56, 8, "persona"), ("La puerta de la oficina", 82, 46, 8, "puerta")],
    5: [("El reloj", 22, 26, 8, "reloj"), ("El cuarto sin ventilación", 80, 50, 8, "mascarilla"), ("El tatuador agotado", 48, 62, 8, "cansado")],
    6: [("El cliente que se burla", 24, 58, 8, "burla"), ("La tatuadora", 52, 58, 8, "persona"), ("El dueño", 80, 52, 8, "dueno")],
}

# Luces animadas que se superponen a TUS ilustraciones (si usas las provisionales, ya traen las suyas).
# tipo: "neon" parpadea, "lampara" late suave. x, y, r en % de la imagen.
LUCES_EXTERIOR = [
    {"tipo": "neon", "x": 50, "y": 22, "r": 22, "color": "#FFFFFF"},
]
LUCES_ESCENA = [
    {"tipo": "lampara", "x": 50, "y": 10, "r": 30, "color": "#FFFFFF"},
]

# Lettering de respaldo para cada logo (se usa solo si no subes tu logo_N.png):
# (línea pequeña de arriba, [nombre grande en 1 o 2 líneas])
LOGOS = [
    ("EL DERECHO A TENER", ["DERECHOS"]),
    ("DERECHO A LA", ["EDUCACIÓN"]),
    ("DERECHO AL ACCESO A LA", ["INFORMACIÓN"]),
    ("DERECHO A LA", ["PARTICIPACIÓN", "POLÍTICA"]),
    ("DERECHO AL ACCESO A LA", ["JUSTICIA"]),
    ("DERECHO AL", ["TRABAJO"]),
    ("DERECHO A LA", ["DIGNIDAD"]),
]
LOGOS_BN = True  # True: pasa tus logos a blanco y negro con mucho contraste

# --------------------------------------------------
# 3. Estado de la aplicación
# --------------------------------------------------
ESTADO_INICIAL = {
    "pantalla": "home",   # home, selector, escena, conoce, final
    "actual": 0,          # índice del derecho que se está jugando
    "completados": [],    # índices de derechos terminados
    "pistas": {},         # {indice: [pistas reveladas]}
    "decisiones": {},     # {indice: opción escogida}
    "progreso_mostrado": 0,  # cuántos derechos mostraba la barra la última vez
    "sonido_pref": True,  # sonido activado
}
for clave, valor in ESTADO_INICIAL.items():
    if clave not in st.session_state:
        st.session_state[clave] = valor


def ir_a(pantalla):
    st.session_state.pantalla = pantalla
    st.rerun()


# --------------------------------------------------
# 4. Estilos visuales: blanco y negro, estilo tatuaje
# --------------------------------------------------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Pirata+One&family=Oswald:wght@500;700&display=swap');

/* Página negra, textos blancos */
.stApp { background: #0A0A0A; }
[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 1100px; padding-top: 1.5rem; padding-bottom: 4rem; }
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stWidgetLabel"] p,
.stApp label p, .stApp label span { color: #FFFFFF; }
.stApp h1, .stApp h2, .stApp h3 {
  color: #FFFFFF; font-family: 'Pirata One', 'UnifrakturCook', Georgia, serif; font-weight: 400; letter-spacing: .02em;
}
.stApp h2 { font-size: 2.6rem; line-height: 1.1; }
.stApp h3 { font-size: 1.8rem; }

/* Botones GRANDES: blancos con borde negro / negros con borde blanco (también en la ventana de decisión) */
div[data-testid="stButton"] button, a[data-testid^="stBaseLinkButton"] {
  width: 100%; min-height: 4.4rem; border-radius: 14px; font-weight: 700; letter-spacing: .14em; text-transform: uppercase;
  font-family: 'Oswald', Arial, sans-serif; border: 4px solid #000; background: #FFFFFF; color: #000;
  box-shadow: 0 7px 0 #9A9A9A; transition: transform .1s, box-shadow .1s; margin-bottom: 8px;
}
div[data-testid="stButton"] button p, a[data-testid^="stBaseLinkButton"] p, div[data-testid="stButton"] button *, a[data-testid^="stBaseLinkButton"] * {
  color: inherit !important; font-size: 1.7rem !important; font-weight: 700 !important; letter-spacing: .14em; line-height: 1.1;
}
div[data-testid="stButton"] button[kind="primary"], div[data-testid="stButton"] button[data-testid="stBaseButton-primary"] {
  background: #000; color: #FFF; border: 4px solid #FFF; box-shadow: 0 7px 0 #FFFFFF88;
}
div[data-testid="stButton"] button:hover, a[data-testid^="stBaseLinkButton"]:hover { transform: translateY(3px); box-shadow: 0 4px 0 #9A9A9A; }
div[data-testid="stButton"] button:active, a[data-testid^="stBaseLinkButton"]:active { transform: translateY(7px); box-shadow: 0 0 0 #9A9A9A; }
div[data-testid="stButton"] button:disabled { opacity: .35; box-shadow: none; }

/* Títulos en cinta (banner de tatuaje tradicional) */
.stApp h2 {
  display: inline-block; background: #FFF; color: #000 !important; border: 5px solid #000; box-shadow: 0 0 0 3px #FFF, 7px 8px 0 3px #FFFFFF55;
  padding: .25em .9em .15em .9em; margin: .4rem 0 .8rem 0; border-radius: 6px; transform: rotate(-.8deg);
}
.stApp h2 span, .stApp h2 a { color: #000 !important; }

/* Botón EMPEZAR centrado sobre la imagen de la tienda */
.st-key-portada { position: relative; margin-bottom: 6.4rem; }
.st-key-portada .st-key-btn_empezar { position: absolute; left: 50%; top: calc(100% + 14px); transform: translateX(-50%); width: min(460px, 84%); z-index: 20; }
.st-key-portada .st-key-btn_empezar button { min-height: 4.8rem; animation: latir 1.8s ease-in-out infinite; }
.st-key-portada .st-key-btn_empezar button p { font-size: 2.1rem !important; }
@keyframes latir { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.05); } }

/* Portada */
.hero {
  padding: 2rem; border-radius: 16px; margin: 1.2rem 0 1.2rem 0; border: 4px solid #FFF; outline: 2px dashed #FFF; outline-offset: 6px;
  background: #000; color: #FFF; text-align: center;
}
.hero h1 { color: #FFF; margin: 0; font-size: 4.6rem; line-height: 1; font-family: 'Pirata One', Georgia, serif; font-weight: 400; }
.hero p { color: #FFF; font-size: 1.15rem; line-height: 1.55; margin: 0.8rem auto 0 auto; max-width: 700px; }
.hero .sello { color: #FFF; font-family: 'Oswald', Arial, sans-serif; font-size: .95rem; font-weight: 700; letter-spacing: .3em; }
.adorno { color: #FFF; text-align: center; letter-spacing: .6em; font-size: 1rem; margin: .2rem 0; }

/* Tarjetas blancas con tinta negra */
.carta {
  background: #FFFFFF; color: #000; border: 5px solid #000; border-radius: 16px; padding: 1rem .8rem .9rem .8rem;
  box-shadow: 0 0 0 3px #FFF, 8px 9px 0 3px #FFFFFF44; text-align: center; margin-bottom: .6rem; position: relative; min-height: 270px;
  display: flex; flex-direction: column; align-items: center; justify-content: space-between;
}
.carta.hecho { background: #F0F0F0; }
.carta-num { position: absolute; left: 10px; top: 8px; background: #000; color: #FFF; width: 34px; height: 34px; border-radius: 50%;
             display: flex; align-items: center; justify-content: center; font-family: 'Oswald', Arial, sans-serif; font-weight: 700; }
.carta-logo { width: 100%; min-height: 170px; display: flex; align-items: center; justify-content: center; }
.carta-logo img { max-width: 100%; max-height: 170px; object-fit: contain; display: block; }
.carta-nombre { color: #000; font-family: 'Oswald', Arial, sans-serif; font-weight: 700; font-size: 1.05rem; text-transform: uppercase; letter-spacing: .06em; margin-top: .4rem; }
.carta-estado { margin-top: .5rem; display: inline-block; padding: 3px 14px; border-radius: 999px; font-family: 'Oswald', Arial, sans-serif; font-weight: 700;
                letter-spacing: .1em; font-size: .85rem; border: 3px solid #000; color: #000; background: #FFF; }
.carta.hecho .carta-estado { background: #000; color: #FFF; }
.lt-pre { color: #000; font-family: 'Oswald', Arial, sans-serif; font-weight: 700; letter-spacing: .12em; font-size: .85rem; border-bottom: 3px solid #000; padding-bottom: 6px; display: inline-block; }
.lt-nom { color: #000; font-family: 'Pirata One', 'UnifrakturCook', Georgia, serif; line-height: .95; font-size: 3rem; margin-top: 8px; text-shadow: 3px 3px 0 #BBB; }
.lt-nom.dos { font-size: 2.1rem; }
.logo-grande { background: #FFF; border: 5px solid #000; border-radius: 16px; box-shadow: 0 0 0 3px #FFF; padding: 14px; margin: .4rem auto 1rem auto;
               max-width: 420px; display: flex; justify-content: center; }
.logo-grande img { max-width: 100%; max-height: 360px; display: block; }

.situacion { background: #FFF; color: #000; border: 4px solid #000; box-shadow: 0 0 0 3px #FFF; border-radius: 12px;
             padding: 1.1rem 1.3rem; font-size: 1.15rem; line-height: 1.55; margin: .8rem 0 1.2rem 0; }
.pista { background: #FFF; color: #000; border: 4px solid #000; box-shadow: 0 0 0 3px #FFF; border-radius: 12px;
         padding: .8rem 1.1rem; font-size: 1.05rem; line-height: 1.5; margin: .7rem 0; animation: aparece .45s ease-out both; }
.pista .tag { display: inline-block; background: #000; color: #FFF; font-family: 'Oswald', Arial, sans-serif; letter-spacing: .12em; font-weight: 700;
              font-size: .8rem; padding: 2px 10px; border-radius: 6px; margin-right: 8px; }
.explicacion { background: #FFF; color: #000; border: 4px solid #000; box-shadow: 0 0 0 3px #FFF; border-radius: 12px;
               padding: 1.1rem 1.3rem; font-size: 1.1rem; line-height: 1.55; margin: 1rem 0; }
.resumen { color: #000; font-size: 1.12rem; line-height: 1.6; }
.titulo-carta { color: #000; font-family: 'Pirata One', Georgia, serif; font-size: 2.2rem; line-height: 1.05; margin-bottom: .4rem; }

/* Resultado de la decisión: correcto / incorrecto */
.veredicto { border: 5px solid #000; box-shadow: 0 0 0 3px #FFF; border-radius: 14px; padding: .8rem 1.2rem; margin: .6rem 0 .9rem 0;
             font-family: 'Pirata One', Georgia, serif; font-size: 2.4rem; line-height: 1.1; animation: aparece .45s ease-out both; }
.veredicto.ok { background: #000; color: #FFF; border-color: #FFF; }
.veredicto.no { background: #FFF; color: #000; background-image: repeating-linear-gradient(45deg, #FFF 0 12px, #E4E4E4 12px 24px); }
.veredicto small { display: block; font-family: Arial, sans-serif; font-size: 1.05rem; line-height: 1.5; margin-top: .3rem; }
.op { display: flex; gap: 12px; align-items: flex-start; background: #FFF; color: #000; border: 4px solid #000; box-shadow: 0 0 0 3px #FFF;
      border-radius: 12px; padding: .7rem 1rem; margin: .5rem 0; font-size: 1.05rem; line-height: 1.45; }
.op .marca { flex: 0 0 auto; width: 34px; height: 34px; border-radius: 50%; display: flex; align-items: center; justify-content: center;
             font-weight: 900; font-size: 1.2rem; border: 3px solid #000; }
.op-ok .marca { background: #000; color: #FFF; }
.op-no .marca { background: #FFF; color: #000; }
.op-no { background-image: repeating-linear-gradient(45deg, #FFF 0 12px, #F1F1F1 12px 24px); }
.op .tuya { display: inline-block; margin-left: 10px; background: #000; color: #FFF; font-family: 'Oswald', Arial, sans-serif; font-size: .72rem;
            letter-spacing: .12em; padding: 2px 8px; border-radius: 6px; vertical-align: middle; }

.pie { text-align: center; color: #FFF; opacity: .7; font-size: .9rem; margin-top: 3rem; }
@keyframes aparece { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
.carta, .situacion, .explicacion, .hero { animation: aparece .5s ease-out both; }
@media (prefers-reduced-motion: reduce) { .carta, .situacion, .explicacion, .hero, .pista, .veredicto { animation: none; } }
@media (max-width: 700px) {
  .hero h1 { font-size: 3rem; }
  .hero { padding: 1.3rem; }
  .stApp h2 { font-size: 2rem; }
}
</style>
""",
    unsafe_allow_html=True,
)


# --------------------------------------------------
# 5. Funciones de ayuda
# --------------------------------------------------
def bloque(html_texto):
    """Muestra HTML sin sangrías ni líneas vacías (evita que Markdown lo rompa)."""
    limpio = "\n".join(l.strip() for l in html_texto.splitlines() if l.strip())
    st.markdown(limpio, unsafe_allow_html=True)


def ruta_imagen(nombre):
    """Busca imagenes/<nombre>.png (o .jpg, .jpeg, .webp). Devuelve la ruta o None."""
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        ruta = os.path.join(CARPETA_IMG, nombre + ext)
        if os.path.exists(ruta):
            return ruta
    return None


def proporcion_de(ruta):
    """Ancho/alto de la imagen (16/9 si todavía no hay imagen)."""
    if not ruta:
        return 16 / 9
    with Image.open(ruta) as im:
        return im.width / im.height


def mostrar_escena(*, clave, modo, alt, nombre, hotspots=None, encontrados=None,
                   ayuda=False, neon="", luces=None, puerta=False, acto=None):
    """Dibuja la escena animada (fachada o interior). Devuelve el objeto tocado, si lo hubo."""
    ruta = ruta_imagen(nombre)
    return escena_componente(
        modo=modo,
        alt=alt,
        imagen=f"imagenes/{os.path.basename(ruta)}" if ruta else None,
        proporcion=proporcion_de(ruta),
        hotspots=[
            {"k": k, "nombre": h[0], "x": h[1], "y": h[2], "r": h[3], "icono": h[4]}
            for k, h in enumerate(hotspots or [])
        ],
        encontrados=list(encontrados or []),
        ayuda=ayuda,
        sonido=st.session_state.sonido_pref,
        calibracion=MODO_CALIBRACION and modo != "exterior",
        neon=neon,
        puerta=puerta,
        acto=acto,
        flash=FLASH_INCRUSTADO,
        luces=luces or [],
        key=clave,
        default=None,
    )


# Tus 5 dibujos de flash (ya incluidos). Salen en las vitrinas de la fachada y en los cuadros de la pared.
FLASH_INCRUSTADO = [
    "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",
]

# Para que la mejor opción no esté siempre en el mismo lugar: se reparte en distintas posiciones.
for _n, _d in enumerate(DERECHOS):
    _ops = _d["opciones"]
    _k = [j for j, o in enumerate(_ops) if o[1]][0]
    _ops.insert([0, 2, 1, 0, 2, 1, 2][_n] % len(_ops), _ops.pop(_k))


# Los 7 logos de la serie ya vienen incluidos aquí (en blanco y negro). Si subes logo_N.png a la carpeta "imagenes", ese reemplaza al incluido.
LOGOS_INCRUSTADOS = [
    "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",
]


@st.cache_data(show_spinner=False)
def logo_base64(i):
    """Tu logo_N.png listo para mostrar: sobre fondo blanco y (si LOGOS_BN) en blanco y negro. None si no hay logo."""
    ruta = ruta_imagen(f"logo_{i + 1}")
    if not ruta:
        return LOGOS_INCRUSTADOS[i] if i < len(LOGOS_INCRUSTADOS) else None
    logo = Image.open(ruta).convert("RGBA")
    sobre_blanco = Image.new("RGBA", logo.size, (255, 255, 255, 255))
    sobre_blanco.alpha_composite(logo)
    resultado = sobre_blanco.convert("RGB")
    if LOGOS_BN:
        gris = ImageOps.autocontrast(resultado.convert("L"), cutoff=2)
        if gris.getextrema()[0] > 235:  # era un logo blanco sobre transparente: se invierte
            sobre_negro = Image.new("RGBA", logo.size, (0, 0, 0, 255))
            sobre_negro.alpha_composite(logo)
            gris = ImageOps.invert(ImageOps.autocontrast(sobre_negro.convert("L"), cutoff=2))
        resultado = gris.convert("RGB")
    resultado.thumbnail((700, 700))
    memoria = io.BytesIO()
    resultado.save(memoria, "PNG", optimize=True)
    return base64.b64encode(memoria.getvalue()).decode("ascii")


def logos_propios():
    """Lista con tu logo_N.png (en base64) para cada derecho; None donde no hayas subido uno."""
    return [logo_base64(i) for i in range(TOTAL)]


def mostrar_logo(i):
    """Logo grande de la pantalla 'Conoce el derecho': tu imagen o el logo de tatuaje tradicional."""
    derechos_componente(
        modo="logo", i=i, propios=logos_propios(), completados=[], nombres=[d["nombre"] for d in DERECHOS],
        sonido=False, key=f"logo_{i}", default=None,
    )


def barra_progreso():
    """Barra animada: una máquina de tatuar pasa sobre un stencil y lo va dejando en tinta."""
    hechos = len(st.session_state.completados)
    antes = st.session_state.progreso_mostrado
    progreso_componente(
        total=TOTAL, hechos=hechos, antes=antes,
        sonido=st.session_state.sonido_pref,
        key="progreso", default=None,
    )
    st.session_state.progreso_mostrado = hechos


def barra_superior():
    """Inicio, sonido y barra de progreso: presentes en todas las pantallas internas."""
    col_inicio, col_progreso = st.columns([1, 3])
    with col_inicio:
        if st.button("Inicio", key="btn_inicio"):
            ir_a("home")
        st.session_state.sonido_pref = st.toggle(
            "Sonido", value=st.session_state.sonido_pref, key="w_sonido")
    with col_progreso:
        barra_progreso()


def aciertos():
    """Cuántas decisiones fueron la mejor opción."""
    return sum(1 for i, dec in st.session_state.decisiones.items() if DERECHOS[i]["opciones"][dec][1])


def pie_de_pagina():
    bloque(
        """
        <div class="pie">
        Contenido basado en la serie «Derechos. Son tuyos. Defiéndelos.» de Espacios Abiertos
        y el Centro de Periodismo Investigativo. Materiales pertenecen a sus autores.
        Esta aplicación no recopila ni guarda datos personales.
        </div>
        """
    )


# --------------------------------------------------
# 6. Pantallas
# --------------------------------------------------
def pantalla_home():
    with st.container(key="portada"):
        mostrar_escena(
            clave="exterior", modo="exterior", nombre="exterior_shop",
            alt="Ilustración en blanco y negro de la fachada de un tattoo shop de noche, con el letrero «Bajo la piel» y la puerta abierta.",
            neon="BAJO LA PIEL", luces=LUCES_EXTERIOR,
        )
        # Este botón se coloca encima de la imagen, en el centro (ver el CSS .st-key-portada)
        if st.button("EMPEZAR ▸", type="primary", key="btn_empezar"):
            ir_a("selector")
    bloque(
        """
        <div class="hero">
        <div class="sello">JUEGO EDUCATIVO</div>
        <h1>Bajo la piel</h1>
        <div class="adorno">✦ ✦ ✦</div>
        <p>Entra al estudio, mira lo que pasa y descubre qué derechos están en juego
        en el día a día de quienes tatúan.</p>
        </div>
        """
    )
    st.link_button("Sobre el proyecto", URL_PROYECTO)
    st.session_state.sonido_pref = st.toggle(
        "Sonido", value=st.session_state.sonido_pref, key="w_sonido_home")
    if URL_APP:
        st.caption("Comparte el juego copiando este enlace:")
        st.code(URL_APP, language=None)
    pie_de_pagina()


def pantalla_selector():
    barra_superior()
    st.markdown("## ¿Cuánto conoces tus derechos?")
    st.write("Toca **JUGAR** debajo del derecho que quieras. Completa los 7 para terminar el juego.")
    columnas = st.columns(3, gap="medium")
    todos = logos_propios()
    for k, d in enumerate(DERECHOS):
        with columnas[k % 3]:
            hecho = k in st.session_state.completados
            derechos_componente(
                modo="carta", i=k, completados=[k] if hecho else [],
                propios=[todos[j] if j == k else None for j in range(TOTAL)],
                nombres=[], sonido=False, key=f"carta_{k}", default=None,
            )
            if st.button("REPASAR ✓" if hecho else "JUGAR →", type="secondary" if hecho else "primary", key=f"sel_{k}"):
                st.session_state.actual = k
                ir_a("escena")
    pie_de_pagina()


@st.dialog("¿Qué harías tú?")
def dialogo_decision(i):
    d = DERECHOS[i]
    st.write(d["pregunta"])
    textos = [op[0] for op in d["opciones"]]
    seleccion = st.radio("Escoge una opción:", textos, index=None, key=f"radio_{i}")
    if st.button("Confirmar", type="primary", key=f"confirmar_{i}"):
        if seleccion is None:
            st.warning("Escoge una opción antes de confirmar.")
        else:
            st.session_state.decisiones[i] = textos.index(seleccion)
            st.rerun()  # cierra la ventana


def mostrar_resultado(d, decision):
    """Dice si la decisión fue correcta o incorrecta y marca cada opción."""
    _, correcta, retro = d["opciones"][decision]
    if correcta:
        bloque(f'<div class="veredicto ok">✓ ¡Correcto!<small>{html_lib.escape(retro)}</small></div>')
    else:
        bloque(f'<div class="veredicto no">✗ Incorrecto<small>{html_lib.escape(retro)}</small></div>')
    filas = ""
    for n, (texto, es_correcta, _) in enumerate(d["opciones"]):
        marca = "✓" if es_correcta else "✗"
        tuya = '<span class="tuya">TU RESPUESTA</span>' if n == decision else ""
        filas += (f'<div class="op {"op-ok" if es_correcta else "op-no"}">'
                  f'<span class="marca">{marca}</span><span>{html_lib.escape(texto)}{tuya}</span></div>')
    bloque(f"<div>{filas}</div>")


def pantalla_escena():
    i = st.session_state.actual
    d = DERECHOS[i]
    barra_superior()
    derechos_componente(
        modo="logo", i=i, ancho=170, propios=logos_propios(), completados=[], nombres=[], sonido=False, key=f"titulo_{i}", default=None,
    )
    st.markdown(f"## {i + 1}. {d['nombre']}")
    bloque(f'<div class="situacion">{d["escena"]}</div>')

    reveladas = st.session_state.pistas.setdefault(i, [])
    st.markdown("### Toca los objetos para descubrir las 3 pistas")
    ayuda = st.checkbox("Mostrar ayuda (marca los objetos pendientes)", key=f"ayuda_{i}")

    toque = mostrar_escena(
        clave=f"escena_{i}", modo="escena", nombre=f"escena_{i + 1}", alt=d["alt"],
        hotspots=HOTSPOTS[i], encontrados=reveladas, ayuda=ayuda, luces=LUCES_ESCENA, acto=i,
    )
    # El componente avisa cuando se toca un objeto: se guarda la pista y se redibuja con su ✓
    if toque and st.session_state.get(f"ultimo_toque_{i}") != toque["t"]:
        st.session_state[f"ultimo_toque_{i}"] = toque["t"]
        if toque["k"] not in reveladas:
            reveladas.append(toque["k"])
        st.rerun()

    pendientes = [k for k in range(3) if k not in reveladas]
    if pendientes:
        st.caption("Si no puedes tocar los objetos, usa estos botones:")
        for k in pendientes:
            if st.button(f"Mirar: {HOTSPOTS[i][k][0]}", key=f"mirar_{i}_{k}"):
                reveladas.append(k)
                st.rerun()
    st.markdown(f"**Pistas encontradas: {len(reveladas)} de 3**")
    for k in sorted(reveladas):
        _icono, titulo, texto = d["pistas"][k]
        nombre = HOTSPOTS[i][k][0]
        bloque(f'<div class="pista"><span class="tag">PISTA {k + 1}</span><b>{titulo}</b> · <i>{nombre}</i><br>{texto}</div>')

    decision = st.session_state.decisiones.get(i)
    if decision is None:
        todas = len(reveladas) == 3
        if not todas:
            st.caption("Encuentra las 3 pistas para poder continuar.")
        if st.button("Continuar →", type="primary", disabled=not todas, key=f"cont_{i}"):
            dialogo_decision(i)
    else:
        st.markdown("### Tu decisión")
        mostrar_resultado(d, decision)
        bloque(f'<div class="explicacion">{d["explicacion"]}</div>')
        col1, col2 = st.columns(2)
        with col1:
            if not d["opciones"][decision][1]:
                if st.button("Intentar otra vez", key=f"otra_{i}"):
                    del st.session_state.decisiones[i]
                    st.session_state.pop(f"radio_{i}", None)
                    st.rerun()
        with col2:
            if st.button("Conoce el derecho →", type="primary", key=f"conoce_{i}"):
                ir_a("conoce")
    pie_de_pagina()


def pantalla_conoce():
    i = st.session_state.actual
    d = DERECHOS[i]
    barra_superior()
    st.markdown("## Conoce el derecho")
    mostrar_logo(i)
    bloque(
        f"""
        <div class="carta" style="min-height:0; align-items:flex-start; text-align:left;">
        <div class="titulo-carta">{d['nombre']}</div>
        <div class="resumen">{d['resumen']}</div>
        </div>
        """
    )
    st.markdown("### Video")
    st.video(f"https://www.youtube.com/watch?v={d['video']}")
    st.markdown("### Material para profundizar")
    col1, col2 = st.columns(2)
    with col1:
        st.link_button("Material educativo (PDF)", d["pdf"])
    with col2:
        st.link_button("Formato libro B/N (PDF)", d["pdf_bn"])

    st.write("")
    if st.button("Continuar →", type="primary", key=f"seguir_{i}"):
        if i not in st.session_state.completados:
            st.session_state.completados.append(i)
        if len(st.session_state.completados) == TOTAL:
            ir_a("final")
        else:
            ir_a("selector")
    pie_de_pagina()


def pantalla_final():
    barra_superior()
    st.balloons()
    bloque(
        f"""
        <div class="hero">
        <div class="sello">¡MISIÓN CUMPLIDA!</div>
        <h1>Felicitaciones</h1>
        <div class="adorno">✦ ✦ ✦</div>
        <p>Ahora eres un tatuador o tatuadora que comprende sus derechos. Ya sabes
        reconocerlos en el estudio, hablar de ellos y defenderlos junto a tu comunidad.</p>
        <p><b>Decisiones acertadas: {aciertos()} de {TOTAL}</b></p>
        </div>
        """
    )
    col1, col2 = st.columns(2)
    with col1:
        st.link_button("Conoce más sobre la serie", URL_PROYECTO)
    with col2:
        if st.button("Jugar de nuevo", key="btn_reiniciar"):
            for clave, valor in ESTADO_INICIAL.items():
                if clave in ("sonido_pref", "pantalla"):
                    continue
                st.session_state[clave] = type(valor)() if isinstance(valor, (list, dict)) else valor
            for i in range(TOTAL):
                st.session_state.pop(f"radio_{i}", None)
            st.session_state.pantalla = "selector"
            st.rerun()
    if URL_APP:
        st.caption("Comparte el juego copiando este enlace:")
        st.code(URL_APP, language=None)
    pie_de_pagina()


# --------------------------------------------------
# 6b. Componentes animados (HTML + JavaScript incluidos aquí mismo)
# Al arrancar, la app los guarda en una carpeta temporal y Streamlit los carga desde ahí.
# No necesitas crear ningún archivo ni carpeta aparte.
# --------------------------------------------------
HTML_JUEGO = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Escena interactiva</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Pirata+One&display=swap" rel="stylesheet">
<style>
  html, body { margin: 0; padding: 0; background: transparent; font-family: Arial, Helvetica, sans-serif; overflow: hidden; }

  /* Marco blanco grueso: contraste sobre cualquier fondo */
  #marco {
    position: relative; width: 100%; box-sizing: border-box; overflow: hidden; --u: 10px;
    border: 5px solid #FFFFFF; border-radius: 14px; background: #F4F1EA;
    box-shadow: 0 0 0 3px #000, 0 8px 0 3px #000;
  }
  #mundo { position: absolute; inset: 0; transform-origin: 50% 55%; animation: respiro 18s ease-in-out infinite; }
  #img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: none; }
  #arte { position: absolute; inset: 0; width: 100%; height: 100%; display: none; }

  /* Objetos provisionales dibujados en tinta (se ven solo mientras no subas tu ilustración) */
  .prop { position: absolute; transform: translate(-50%, -50%); pointer-events: none; aspect-ratio: 1 / 1; border-radius: 50%;
          background: #FFFFFF; border: 5px solid #000; box-shadow: 4px 5px 0 #000; box-sizing: border-box;
          animation: flota 3.4s ease-in-out infinite; }
  .prop svg { position: absolute; left: 12%; top: 12%; width: 76%; height: 76%; display: block; }

  .luz { position: absolute; transform: translate(-50%, -50%); aspect-ratio: 1 / 1; border-radius: 50%;
         mix-blend-mode: screen; pointer-events: none; opacity: .75; }
  .luz.neon { animation: parpadeo 5s infinite; }
  .luz.lampara { animation: pulso 4s ease-in-out infinite; }

  #vineta { position: absolute; inset: 0; pointer-events: none;
            background: radial-gradient(ellipse at center, transparent 62%, rgba(0, 0, 0, .35) 100%); }
  #particulas { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }

  .zona { position: absolute; transform: translate(-50%, -50%); aspect-ratio: 1 / 1; border-radius: 50%;
          cursor: pointer; box-sizing: border-box; outline: none; transition: box-shadow .2s; }
  .zona:hover, .zona:focus-visible { box-shadow: 0 0 0 4px #FFF, 0 0 0 8px #000; }
  .zona.ayuda { border: 5px dashed #000; box-shadow: 0 0 0 3px #FFF; animation: latido 1.4s ease-in-out infinite; }
  .zona.hallado { border: 6px solid #000; box-shadow: 0 0 0 3px #FFF; background: rgba(255, 255, 255, .55); }
  .zona.hallado::after { content: "\2713"; position: absolute; right: -6%; top: -6%; width: 36%; aspect-ratio: 1 / 1; border-radius: 50%;
                         background: #000; color: #FFF; border: 3px solid #FFF; display: flex; align-items: center; justify-content: center;
                         font-weight: 900; font-size: clamp(14px, 3vw, 30px); box-sizing: border-box; }
  .zona.nuevo { animation: pop .5s ease-out; }
  .etiqueta { position: absolute; top: 100%; left: 50%; transform: translateX(-50%); margin-top: 8px; display: none;
              background: #000; color: #FFF; font-size: 14px; font-weight: 700; padding: 3px 10px; border-radius: 6px;
              border: 2px solid #FFF; white-space: nowrap; }
  .zona.hallado .etiqueta { display: block; }
  .modo-calibracion .zona { border: 3px dashed #000; box-shadow: 0 0 0 3px #FFF; }
  .modo-calibracion .zona .etiqueta { display: block; }

  #aviso { position: absolute; left: 50%; bottom: 14px; transform: translateX(-50%); background: #FFF; color: #000;
           padding: 8px 18px; border-radius: 999px; font-weight: 800; font-size: 15px; opacity: 0; transition: opacity .25s;
           border: 3px solid #000; pointer-events: none; max-width: 90%; text-align: center; }
  #aviso.visible { opacity: 1; }
  #entrar { display: none; position: absolute; left: 51.25%; top: 86%; transform: translate(-50%, -50%); z-index: 5; cursor: pointer;
            background: #000; color: #FFF; border: 4px solid #FFF; border-radius: 14px; padding: .45em 1.1em .35em 1.1em;
            font: 700 clamp(18px, 3.4vw, 38px) 'Oswald', Arial, sans-serif; letter-spacing: .16em; box-shadow: 0 7px 0 #FFFFFF99, 0 0 0 4px #000;
            animation: entrarlat 1.6s ease-in-out infinite; }
  #entrar:hover, #entrar:focus-visible { background: #FFF; color: #000; border-color: #000; outline: none; }
  #entrar span { display: inline-block; animation: flecha 1s ease-in-out infinite; }
  @keyframes entrarlat { 0%, 100% { transform: translate(-50%, -50%) scale(1); } 50% { transform: translate(-50%, -50%) scale(1.06); } }
  @keyframes flecha { 0%, 100% { transform: translateX(0); } 50% { transform: translateX(8px); } }
  #coord { position: absolute; left: 10px; top: 10px; display: none; background: #000; color: #FFF; font-size: 15px;
           font-weight: 700; padding: 4px 10px; border-radius: 8px; pointer-events: none; }

  .burbuja { opacity: 0; transform-box: fill-box; transform-origin: 50% 100%; animation: burbuja 10s infinite both; }
  @keyframes burbuja { 0% { opacity: 0; transform: scale(.2); } 3% { opacity: 1; transform: scale(1.12); } 5% { transform: scale(1); } 30% { opacity: 1; transform: scale(1); } 34%, 100% { opacity: 0; transform: scale(.6); } }
  .ciclo2 { opacity: 0; animation: ciclo2 8s infinite both; }
  .ciclo3 { opacity: 0; animation: ciclo3 12s infinite both; }
  @keyframes ciclo2 { 0% { opacity: 0; } 5% { opacity: 1; } 45% { opacity: 1; } 50%, 100% { opacity: 0; } }
  @keyframes ciclo3 { 0% { opacity: 0; } 4% { opacity: 1; } 29% { opacity: 1; } 33%, 100% { opacity: 0; } }
  @media (prefers-reduced-motion: reduce) { .burbuja { opacity: 1; animation: none; } .ciclo2, .ciclo3 { animation: none; opacity: 0; } .ciclo2:first-of-type, .ciclo3:first-of-type { opacity: 1; } }
  .estrella { animation: titila 3s ease-in-out infinite; }
  .neonparp { animation: parpadeo 6s infinite; }
  .farol { animation: pulso 3.5s ease-in-out infinite; }
  .gato { animation: cola 2.6s ease-in-out infinite; transform-origin: 0 0; }

  @keyframes respiro { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.035); } }
  @keyframes parpadeo { 0%, 18%, 22%, 25%, 53%, 57%, 100% { opacity: 1; } 20%, 24%, 55% { opacity: .3; } }
  @keyframes pulso { 0%, 100% { opacity: .45; } 50% { opacity: 1; } }
  @keyframes titila { 0%, 100% { opacity: 1; } 50% { opacity: .2; } }
  @keyframes flota { 0%, 100% { transform: translate(-50%, -50%); } 50% { transform: translate(-50%, calc(-50% - 7px)); } }
  @keyframes cola { 0%, 100% { transform: rotate(-8deg); } 50% { transform: rotate(10deg); } }
  @keyframes latido { 0%, 100% { transform: translate(-50%, -50%) scale(1); } 50% { transform: translate(-50%, -50%) scale(1.12); } }
  @keyframes pop { 0% { transform: translate(-50%, -50%) scale(.4); } 70% { transform: translate(-50%, -50%) scale(1.25); } 100% { transform: translate(-50%, -50%) scale(1); } }

  @media (prefers-reduced-motion: reduce) {
    #mundo, #entrar, #entrar span, .luz, .neonparp, .estrella, .farol, .gato, .prop, .zona.ayuda, .zona.nuevo { animation: none !important; }
  }
</style>
</head>
<body>
<div id="marco" role="img">
  <div id="mundo">
    <img id="img" alt="">
    <svg id="arte" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true"></svg>
    <div id="capaProps"></div>
    <div id="capaLuces"></div>
    <div id="capaZonas"></div>
  </div>
  <canvas id="particulas"></canvas>
  <div id="vineta"></div>
  <div id="coord"></div>
  <div id="aviso" role="status" aria-live="polite"></div>
  <button id="entrar" type="button">ENTRAR <span>▸</span></button>
</div>

<script>
/* ---------- Comunicación con Streamlit (sin librerías ni compilación) ---------- */
function enviar(tipo, datos) {
  window.parent.postMessage(Object.assign({ isStreamlitMessage: true, type: tipo }, datos), "*");
}
enviar("streamlit:componentReady", { apiVersion: 1 });

const marco = document.getElementById("marco");
const mundo = document.getElementById("mundo");
const img = document.getElementById("img");
const arte = document.getElementById("arte");
const capaProps = document.getElementById("capaProps");
const capaLuces = document.getElementById("capaLuces");
const capaZonas = document.getElementById("capaZonas");
const aviso = document.getElementById("aviso");
const coord = document.getElementById("coord");
const lienzo = document.getElementById("particulas");
const pincel = lienzo.getContext("2d");
const reducir = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

let args = null, ultimaImagen = null, firmaArte = "", firmaLuces = "", firmaProps = "";
let hallados = new Set(), primera = true, temporizadorAviso = null;

/* ---------- Sonido (Web Audio: se genera sin archivos) ---------- */
let ctx = null;
function audio() {
  if (!args || !args.sonido) return null;
  try {
    if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
    if (ctx.state === "suspended") ctx.resume().catch(function () {});
    return ctx;
  } catch (e) { return null; }
}
function tono(f1, f2, dur, tipo, vol, retraso) {
  const c = audio(); if (!c) return;
  const t0 = c.currentTime + (retraso || 0);
  const o = c.createOscillator(), g = c.createGain();
  o.type = tipo;
  o.frequency.setValueAtTime(f1, t0);
  o.frequency.exponentialRampToValueAtTime(f2, t0 + dur);
  g.gain.setValueAtTime(0.0001, t0);
  g.gain.exponentialRampToValueAtTime(vol, t0 + 0.015);
  g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
  o.connect(g); g.connect(c.destination);
  o.start(t0); o.stop(t0 + dur + 0.03);
}
function sonidoAcierto() { tono(660, 660, 0.14, "sine", 0.12, 0); tono(990, 990, 0.22, "sine", 0.12, 0.12); }
function sonidoFallo() { tono(220, 160, 0.14, "triangle", 0.08, 0); }

/* ---------- Iconos en tinta (blanco y negro, estilo flash de tatuaje) ---------- */
const ICONOS = {
  puerta: '<rect x="26" y="8" width="48" height="84" rx="4"/><rect x="34" y="18" width="14" height="28" rx="2"/><rect x="52" y="18" width="14" height="28" rx="2"/><rect x="34" y="54" width="32" height="30" rx="2"/><circle cx="65" cy="50" r="3.5" fill="#000"/>',
  mochila: '<path d="M40 26 C40 8 60 8 60 26"/><rect x="22" y="26" width="56" height="64" rx="20"/><rect x="33" y="56" width="34" height="24" rx="6"/><path d="M33 66 H67"/><path d="M50 26 V40"/>',
  cartel: '<rect x="22" y="14" width="56" height="78" rx="6"/><rect x="38" y="6" width="24" height="16" rx="4" fill="#000"/><path d="M32 42 H68 M32 56 H68 M32 70 H56"/>',
  folleto: '<path d="M26 10 H66 L76 20 V90 H26 Z"/><path d="M66 10 V20 H76"/><path d="M34 38 H66 M34 52 H66 M34 66 H54"/>',
  persona: '<circle cx="50" cy="28" r="15"/><path d="M22 92 C22 58 78 58 78 92 Z"/>',
  nota: '<path d="M18 20 H82 V66 L66 82 H18 Z"/><path d="M66 82 V66 H82"/><path d="M28 38 H70 M28 52 H58"/><path d="M62 28 L72 28" stroke-width="0"/>',
  sobre: '<rect x="12" y="26" width="76" height="50" rx="5"/><path d="M12 28 L50 58 L88 28"/>',
  laptop: '<rect x="24" y="20" width="52" height="42" rx="4"/><path d="M10 72 H90 L82 82 H18 Z"/><path d="M34 34 H66 M34 46 H56"/>',
  edificio: '<path d="M8 36 L50 10 L92 36 Z"/><rect x="18" y="42" width="10" height="34" fill="#000"/><rect x="38" y="42" width="10" height="34" fill="#000"/><rect x="58" y="42" width="10" height="34" fill="#000"/><rect x="76" y="42" width="8" height="34" fill="#000"/><rect x="8" y="76" width="84" height="12"/>',
  megafono: '<path d="M16 40 L56 22 V78 L16 60 Z"/><rect x="22" y="60" width="14" height="22" rx="3"/><path d="M68 38 Q78 50 68 62"/><path d="M76 28 Q94 50 76 72"/>',
  dialogo: '<path d="M12 14 H60 Q66 14 66 20 V42 Q66 48 60 48 H34 L22 58 V48 H18 Q12 48 12 42 Z"/><path d="M40 54 H82 Q88 54 88 60 V76 Q88 82 82 82 H78 V92 L66 82 H46 Q40 82 40 76 Z"/>',
  microfono: '<rect x="36" y="8" width="28" height="48" rx="14"/><path d="M26 42 Q26 70 50 70 Q74 70 74 42"/><path d="M50 70 V88 M34 90 H66"/><path d="M36 26 H64 M36 36 H64"/>',
  telefono: '<rect x="28" y="6" width="44" height="88" rx="9"/><rect x="34" y="18" width="32" height="54" rx="2"/><circle cx="50" cy="83" r="4" fill="#000"/><path d="M40 32 H60 M40 44 H60 M40 56 H52"/>',
  reloj: '<circle cx="50" cy="50" r="38"/><path d="M50 50 V24 M50 50 L68 60" stroke-width="6"/><path d="M50 16 V22 M50 78 V84 M16 50 H22 M78 50 H84"/><circle cx="50" cy="50" r="4" fill="#000"/>',
  mascarilla: '<path d="M14 34 Q50 18 86 34 V60 Q50 84 14 60 Z"/><path d="M14 40 Q4 48 14 56 M86 40 Q96 48 86 56"/><path d="M28 44 H72 M28 54 H72"/>',
  cansado: '<circle cx="48" cy="52" r="36"/><path d="M28 42 L40 54 M40 42 L28 54 M56 42 L68 54 M68 42 L56 54"/><path d="M34 72 Q48 62 62 72"/><path d="M82 16 Q92 32 82 38 Q72 32 82 16 Z" fill="#000"/>',
  burla: '<circle cx="50" cy="50" r="38"/><path d="M30 38 L44 42 M56 42 L70 38"/><circle cx="38" cy="50" r="3" fill="#000"/><circle cx="62" cy="50" r="3" fill="#000"/><path d="M30 64 Q52 80 72 58"/>',
  dueno: '<circle cx="50" cy="26" r="14"/><path d="M22 92 C22 56 78 56 78 92 Z"/><path d="M50 56 L43 70 L50 88 L57 70 Z" fill="#000"/>',
  corazon: '<path d="M50 90 C6 58 10 18 34 18 C44 18 50 26 50 34 C50 26 56 18 66 18 C90 18 94 58 50 90 Z"/><path d="M28 32 Q22 40 24 50"/>',
  ancla: '<circle cx="50" cy="16" r="8"/><path d="M50 24 V84 M34 40 H66"/><path d="M16 60 Q20 86 50 86 Q80 86 84 60"/><path d="M16 60 L10 70 M16 60 L26 66 M84 60 L90 70 M84 60 L74 66"/>',
  daga: '<path d="M50 4 L62 52 H38 Z"/><rect x="26" y="52" width="48" height="9" rx="3" fill="#000"/><rect x="45" y="61" width="10" height="22"/><circle cx="50" cy="90" r="6" fill="#000"/>',
  estrella: '<polygon points="50,6 62,38 94,38 68,58 78,90 50,70 22,90 32,58 6,38 38,38"/>',
  calavera: '<path d="M20 50 C20 20 80 20 80 50 C80 62 72 66 68 70 V86 H32 V70 C28 66 20 62 20 50 Z"/><circle cx="37" cy="50" r="8" fill="#000"/><circle cx="63" cy="50" r="8" fill="#000"/><path d="M50 58 L45 68 H55 Z" fill="#000"/><path d="M42 86 V74 M50 86 V74 M58 86 V74"/>',
  rosa: '<circle cx="50" cy="38" r="26"/><path d="M50 18 C70 18 76 40 58 48 C44 54 34 42 44 32"/><path d="M50 64 V94"/><path d="M50 82 Q74 72 80 84 Q66 94 50 82 Z"/>'
};
function icono(nombre) {
  return '<svg viewBox="0 0 100 100" fill="#FFF" stroke="#000" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">' + (ICONOS[nombre] || ICONOS.estrella) + '</svg>';
}
/* Icono anidado dentro del SVG grande */
function iconoEn(nombre, x, y, t) {
  return '<svg x="' + x + '" y="' + y + '" width="' + t + '" height="' + t + '" viewBox="0 0 100 100" fill="#FFF" stroke="#000" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">' + (ICONOS[nombre] || "") + '</svg>';
}

/* ---------- Arte provisional en blanco y negro: fachada e interior ---------- */
function azar(semilla) { let s = semilla; return function () { s = (s * 16807) % 2147483647; return s / 2147483647; }; }
function estrella4(x, y, r) { return '<path class="estrella" d="M ' + x + ' ' + (y - r) + ' Q ' + x + ' ' + y + ' ' + (x + r) + ' ' + y + ' Q ' + x + ' ' + y + ' ' + x + ' ' + (y + r) + ' Q ' + x + ' ' + y + ' ' + (x - r) + ' ' + y + ' Q ' + x + ' ' + y + ' ' + x + ' ' + (y - r) + ' Z" fill="#000" style="animation-delay:' + ((x % 7) / 3).toFixed(2) + 's"/>'; }

const DEFS = '<defs>' +
  '<pattern id="ladrillo" width="80" height="40" patternUnits="userSpaceOnUse"><rect width="80" height="40" fill="#FFF"/><path d="M0 39H80M0 19H80M40 0V20M0 20V40M80 20V40" stroke="#222" stroke-width="3" fill="none"/></pattern>' +
  '<pattern id="rayas" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="14" height="14" fill="#FFF"/><line x1="0" y1="0" x2="0" y2="14" stroke="#000" stroke-width="3"/></pattern>' +
  '<pattern id="puntos" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="16" height="16" fill="#FFF"/><circle cx="4" cy="4" r="2.4" fill="#000"/><circle cx="12" cy="12" r="2.4" fill="#000"/></pattern>' +
  '<pattern id="damero" width="120" height="120" patternUnits="userSpaceOnUse"><rect width="120" height="120" fill="#FFF"/><rect width="60" height="60" fill="#000"/><rect x="60" y="60" width="60" height="60" fill="#000"/></pattern>' +
  '<pattern id="pared" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#F4F1EA"/><path d="M20 0V40" stroke="#CFC9BC" stroke-width="2"/></pattern>' +
  '<linearGradient id="cono" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".30"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>' +
  '</defs>';

/* Emblemas de flash tradicional para las vitrinas (caja 200 x 170) */
const TR = 'stroke="#000" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"';
const FLASH_CORAZON =
  '<path d="M100 156 C16 100 24 34 68 34 C88 34 100 46 100 60 C100 46 112 34 132 34 C176 34 184 100 100 156 Z" fill="#FFF" ' + TR + '/>' +
  '<path d="M44 58 C34 84 48 112 82 138" fill="none" stroke="#000" stroke-width="10" stroke-linecap="round"/>' +
  '<circle cx="100" cy="8" r="9" fill="#000"/><rect x="95" y="14" width="10" height="20" fill="#000"/>' +
  '<rect x="62" y="30" width="76" height="13" rx="6" fill="#000" stroke="#FFF" stroke-width="3"/>' +
  '<path d="M87 44 L113 44 L100 166 Z" fill="#000" stroke="#FFF" stroke-width="3" stroke-linejoin="round"/><path d="M100 52 V146" stroke="#FFF" stroke-width="3"/>';
const FLASH_ROSA =
  '<path d="M100 108 V162" stroke="#000" stroke-width="10" stroke-linecap="round"/>' +
  '<path d="M100 134 C132 114 160 124 164 142 C138 154 112 150 100 134 Z" fill="#000"/>' +
  '<path d="M100 146 C72 128 46 138 40 154 C64 166 90 162 100 146 Z" fill="#000"/>' +
  '<circle cx="100" cy="62" r="46" fill="#FFF" ' + TR + '/>' +
  '<path d="M100 24 C136 24 146 62 118 76 C94 88 70 68 84 48 C94 36 112 42 110 58" fill="none" stroke="#000" stroke-width="6" stroke-linecap="round"/>' +
  '<path d="M60 58 C56 88 78 104 100 102 M140 58 C144 88 122 104 100 102" fill="none" stroke="#000" stroke-width="6" stroke-linecap="round"/>';


/* Imagen de flash (la del usuario) dentro de un rectángulo; si hay varias, se turnan suavemente */
function flashCiclo(flash, idx, x, y, w, h) {
  if (!flash || !flash.length) return "";
  const n = idx.length, cls = n >= 3 ? "ciclo3" : n === 2 ? "ciclo2" : "";
  return idx.map(function (k, j) {
    return '<image class="' + cls + '" style="animation-delay:' + (j * 4) + 's" href="data:image/png;base64,' + flash[k % flash.length] + '" x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" preserveAspectRatio="xMidYMid meet"/>';
  }).join("");
}

function arteExterior(neon, flash) {
  const r = azar(7);
  let estrellas = "";
  for (let n = 0; n < 14; n++) estrellas += estrella4(Math.round(40 + r() * 1520), Math.round(30 + r() * 150), 9 + Math.round(r() * 8));
  /* rayos de fondo, como en una hoja de flash */
  let rayos = "";
  for (let n = 0; n < 24; n += 2) {
    const a1 = n * Math.PI / 12, a2 = (n + 1) * Math.PI / 12;
    rayos += '<polygon points="800,540 ' + Math.round(800 + 1500 * Math.cos(a1)) + ',' + Math.round(540 + 1500 * Math.sin(a1)) + ' ' +
             Math.round(800 + 1500 * Math.cos(a2)) + ',' + Math.round(540 + 1500 * Math.sin(a2)) + '" fill="#E6E1D4"/>';
  }
  /* toldo a rayas con festón */
  let toldo = "";
  for (let k = 0; k < 14; k++) {
    const x = 310 + k * 70, c = k % 2 ? "#FFF" : "#000";
    toldo += '<rect x="' + x + '" y="446" width="70" height="46" fill="' + c + '"/><circle cx="' + (x + 35) + '" cy="492" r="35" fill="' + c + '" stroke="#000" stroke-width="6"/>';
  }
  return DEFS +
  '<rect width="1600" height="900" fill="#F4F1EA"/>' + rayos + estrellas +
  /* fachada */
  '<rect x="300" y="250" width="1000" height="550" fill="url(#ladrillo)" stroke="#000" stroke-width="12"/>' +
  '<rect x="268" y="212" width="1064" height="48" fill="#000"/><line x1="290" y1="236" x2="1310" y2="236" stroke="#FFF" stroke-width="3" stroke-dasharray="16 10"/>' +
  /* letrero en cinta */
  '<polygon points="360,300 450,280 450,420 360,440 396,370" fill="#FFF" stroke="#000" stroke-width="8" stroke-linejoin="round"/>' +
  '<polygon points="1240,300 1150,280 1150,420 1240,440 1204,370" fill="#FFF" stroke="#000" stroke-width="8" stroke-linejoin="round"/>' +
  '<path d="M440 290 Q620 258 800 290 T1160 290 L1160 418 Q980 450 800 418 T440 418 Z" fill="#000" stroke="#000" stroke-width="8" stroke-linejoin="round"/>' +
  '<polygon points="450,420 450,380 410,404" fill="#555"/><polygon points="1150,420 1150,380 1190,404" fill="#555"/>' +
  '<text class="neonparp" x="800" y="388" text-anchor="middle" font-family="\'Pirata One\',\'UnifrakturCook\',Georgia,serif" font-size="118" fill="#FFF" textLength="600" lengthAdjust="spacingAndGlyphs">' + (neon || "BAJO LA PIEL") + '</text>' +
  estrella4(404, 252, 14) + estrella4(1196, 252, 14) +
  toldo +
  /* vitrinas con flash tradicional */
  '<rect x="350" y="530" width="350" height="226" rx="8" fill="#FFF" stroke="#000" stroke-width="10"/><rect x="364" y="544" width="322" height="198" rx="4" fill="none" stroke="#000" stroke-width="3" stroke-dasharray="10 8"/>' +
  (flash && flash.length ? flashCiclo(flash, [0, 3, 1], 364, 546, 322, 194) : '<g transform="translate(450 552) scale(.95)">' + FLASH_CORAZON + '</g>') +
  '<rect x="900" y="530" width="350" height="226" rx="8" fill="#FFF" stroke="#000" stroke-width="10"/><rect x="914" y="544" width="322" height="198" rx="4" fill="none" stroke="#000" stroke-width="3" stroke-dasharray="10 8"/>' +
  (flash && flash.length ? flashCiclo(flash, [2, 4], 914, 546, 322, 194) : '<g transform="translate(975 552) scale(.95)">' + FLASH_ROSA + '</g>') +
  '<rect x="338" y="756" width="374" height="16" fill="#000"/><rect x="888" y="756" width="374" height="16" fill="#000"/>' +
  /* puerta con ventana de arco */
  '<rect x="740" y="522" width="160" height="280" rx="8" fill="#000"/>' +
  '<path d="M762 690 V600 Q762 548 820 548 Q878 548 878 600 V690 Z" fill="#FFF"/><path d="M820 548 V690 M762 620 H878" stroke="#000" stroke-width="5"/>' +
  '<circle cx="868" cy="740" r="9" fill="#FFF"/>' +
  '<g class="neonparp"><rect x="768" y="704" width="104" height="30" rx="6" fill="#FFF"/><text x="820" y="726" font-size="19" font-weight="900" text-anchor="middle" fill="#000" font-family="Arial">ABIERTO</text></g>' +
  /* calle */
  '<rect y="800" width="1600" height="100" fill="url(#rayas)"/><rect y="796" width="1600" height="12" fill="#000"/>' +
  /* farol */
  '<rect x="156" y="380" width="14" height="420" fill="#000"/><rect x="124" y="372" width="78" height="16" rx="8" fill="#000"/><circle cx="163" cy="352" r="22" fill="#FFF" stroke="#000" stroke-width="7"/>' +
  '<g class="farol"><path d="M163 374 L100 600 H226 Z" fill="url(#cono)"/></g>' +
  /* gato */
  '<g transform="translate(1450 800)"><ellipse cx="0" cy="-18" rx="38" ry="22" fill="#000"/><circle cx="34" cy="-38" r="18" fill="#000"/>' +
  '<path d="M24 -50 L28 -68 L38 -52 Z M40 -52 L46 -68 L50 -48 Z" fill="#000"/><circle cx="39" cy="-40" r="3.4" fill="#FFF"/><circle cx="49" cy="-38" r="3.4" fill="#FFF"/>' +
  '<g class="gato"><path d="M -34 -22 C -76 -32 -76 -76 -52 -86" fill="none" stroke="#000" stroke-width="10" stroke-linecap="round"/></g></g>';
}

function arteInterior(flash) {
  const marcos = ["corazon", "ancla", "daga", "rosa", "estrella", "calavera"];
  let paredes = "";
  marcos.forEach(function (n, k) {
    const x = 80 + k * 128, y = 100 + (k % 2) * 16;
    paredes += '<rect x="' + x + '" y="' + y + '" width="108" height="132" rx="6" fill="#FFF" stroke="#000" stroke-width="7"/>' +
      (flash && flash.length ? '<image href="data:image/png;base64,' + flash[k % flash.length] + '" x="' + (x + 8) + '" y="' + (y + 10) + '" width="92" height="112" preserveAspectRatio="xMidYMid meet"/>' : iconoEn(n, x + 10, y + 18, 88));
  });
  return DEFS +
  '<rect width="1600" height="900" fill="url(#pared)"/>' +
  paredes +
  /* ventana con persiana */
  '<rect x="960" y="96" width="360" height="280" rx="8" fill="#FFF" stroke="#000" stroke-width="9"/>' +
  '<g stroke="#000" stroke-width="7">' + [128, 160, 192, 224, 256, 288, 320, 352].map(function (y) { return '<line x1="974" y1="' + y + '" x2="1306" y2="' + y + '"/>'; }).join("") + '</g>' +
  '<path class="estrella" d="M1180 150 l8 16 l16 8 l-16 8 l-8 16 l-8 -16 l-16 -8 l16 -8 Z" fill="#000"/>' +
  /* zócalo y piso en damero */
  '<rect y="566" width="1600" height="26" fill="#000"/>' +
  '<rect y="592" width="1600" height="308" fill="url(#damero)"/><rect y="592" width="1600" height="8" fill="#000"/>' +
  /* lámpara colgante y su luz */
  '<line x1="800" y1="0" x2="800" y2="92" stroke="#000" stroke-width="7"/><path d="M724 152 Q800 64 876 152 Z" fill="#000"/>' +
  '<g class="farol"><path d="M730 154 L470 592 L1130 592 L870 154 Z" fill="url(#cono)"/></g>' +
  /* sillón de tatuar */
  '<g transform="translate(980 600)"><path d="M -150 62 L -116 -42 L 112 -42 L 194 -94 L 236 -64 L 154 42 L 132 62 Z" fill="#000"/>' +
  '<rect x="-22" y="62" width="44" height="106" fill="#000"/><rect x="-118" y="166" width="236" height="24" rx="11" fill="#000"/></g>' +
  /* mesa de trabajo */
  '<g transform="translate(190 620)"><rect x="-130" y="0" width="320" height="26" rx="6" fill="#000"/><rect x="-108" y="26" width="16" height="152" fill="#000"/><rect x="154" y="26" width="16" height="152" fill="#000"/>' +
  '<rect x="-60" y="-30" width="22" height="30" rx="4" fill="#FFF" stroke="#000" stroke-width="5"/><rect x="-20" y="-40" width="22" height="40" rx="4" fill="#FFF" stroke="#000" stroke-width="5"/></g>';
}


/* ---------- Las situaciones, actuadas: personajes animados en tinta ---------- */
function rot(vals, dur) {
  return '<animateTransform attributeName="transform" type="rotate" values="' + vals.map(function (v) { return v + ' 0 0'; }).join(";") + '" dur="' + dur + 's" repeatCount="indefinite"/>';
}
function brazo(lado, a) {
  /* a: { ang, anim:[a1,a2,...], dur, mano } */
  const base = a.ang || 0;
  const mano = a.mano ? iconoEn(a.mano, -30, 62, 60) : "";
  return '<g transform="translate(' + (lado * 30) + ' -165)"><g transform="rotate(' + base + ')">' + (a.anim ? rot(a.anim, a.dur || 1.4) : "") +
    '<line x1="0" y1="0" x2="0" y2="84" stroke="#000" stroke-width="26" stroke-linecap="round"/><line x1="0" y1="2" x2="0" y2="82" stroke="#FFF" stroke-width="11" stroke-linecap="round"/>' +
    '<circle cx="0" cy="90" r="15" fill="#FFF" stroke="#000" stroke-width="7"/>' + mano + '</g></g>';
}
function cara(emo) {
  let cejas = '<line x1="4" y1="-236" x2="26" y2="-236" stroke="#000" stroke-width="6" stroke-linecap="round"/>';
  let boca = '<line x1="8" y1="-196" x2="26" y2="-196" stroke="#000" stroke-width="6" stroke-linecap="round"/>';
  let extra = "";
  if (emo === "enojo") { cejas = '<line x1="2" y1="-244" x2="28" y2="-232" stroke="#000" stroke-width="7" stroke-linecap="round"/>'; boca = '<path d="M8 -192 Q18 -202 28 -192" fill="none" stroke="#000" stroke-width="6" stroke-linecap="round"/>'; }
  if (emo === "triste" || emo === "preocupado") { cejas = '<line x1="2" y1="-232" x2="28" y2="-243" stroke="#000" stroke-width="7" stroke-linecap="round"/>'; boca = '<path d="M8 -190 Q18 -202 28 -190" fill="none" stroke="#000" stroke-width="6" stroke-linecap="round"/>'; }
  if (emo === "burla") { cejas = '<line x1="4" y1="-238" x2="26" y2="-242" stroke="#000" stroke-width="6" stroke-linecap="round"/>'; boca = '<path d="M6 -204 Q18 -176 32 -204 Z" fill="#000" stroke="#000" stroke-width="5" stroke-linejoin="round"/>'; }
  if (emo === "cansado") { extra = '<path d="M6 -208 Q16 -202 26 -208" fill="none" stroke="#000" stroke-width="5" stroke-linecap="round"/>'; boca = '<ellipse cx="18" cy="-194" rx="7" ry="5" fill="#000"/>'; cejas = '<line x1="2" y1="-232" x2="28" y2="-238" stroke="#000" stroke-width="6" stroke-linecap="round"/>'; }
  const ojo = (emo === "cansado") ? '<line x1="8" y1="-222" x2="24" y2="-222" stroke="#000" stroke-width="6" stroke-linecap="round"/>' : '<circle cx="16" cy="-222" r="5.5" fill="#000"/>';
  return ojo + cejas + boca + extra + '<path d="M38 -220 L48 -208 L38 -206" fill="none" stroke="#000" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>';
}
function fig(o) {
  const f = o.flip ? -1 : 1, k = o.s || 1.3, y = o.y || 860;
  const tipo = o.tipo || "cliente";
  const camisa = tipo === "cliente" ? "url(#puntos)" : "#FFF";
  let g = '<g transform="translate(' + o.x + ' ' + y + ') scale(' + (f * k) + ' ' + k + ')">';
  if (o.entra) g = '<g><animateTransform attributeName="transform" type="translate" values="' + (-o.entra) + ' 0;0 0;0 0;' + (-o.entra) + ' 0" keyTimes="0;.14;.86;1" dur="10s" repeatCount="indefinite"/>' + g;
  if (o.mochila) g += '<rect x="-62" y="-176" width="50" height="82" rx="18" fill="#000" stroke="#000" stroke-width="5"/><rect x="-54" y="-130" width="30" height="22" rx="6" fill="#FFF"/>';
  /* piernas */
  const pierna = tipo === "cliente" ? "url(#rayas)" : "#000";
  g += '<rect x="-28" y="-92" width="24" height="92" fill="' + pierna + '" stroke="#000" stroke-width="7"/><rect x="5" y="-92" width="24" height="92" fill="' + pierna + '" stroke="#000" stroke-width="7"/>';
  g += '<ellipse cx="-12" cy="2" rx="22" ry="9" fill="#000"/><ellipse cx="20" cy="2" rx="22" ry="9" fill="#000"/>';
  /* torso, cabeza y brazos (esto "respira") */
  g += '<g><animateTransform attributeName="transform" type="translate" values="0 0;0 ' + (o.bob || -5) + ';0 0" dur="' + (o.bobDur || 2.4) + 's" repeatCount="indefinite"/>';
  g += brazo(-1, o.bA || { ang: 6 });
  g += '<path d="M-36 -172 Q0 -186 36 -172 L30 -86 L-30 -86 Z" fill="' + camisa + '" stroke="#000" stroke-width="7" stroke-linejoin="round"/>';
  if (tipo === "artista") g += '<path d="M-26 -148 L26 -148 L26 -88 L-26 -88 Z" fill="#000"/><path d="M-18 -170 L-18 -148 M18 -170 L18 -148" stroke="#000" stroke-width="6"/>';
  if (tipo === "dueno") g += '<path d="M0 -172 L-9 -150 L0 -104 L9 -150 Z" fill="#000"/>';
  g += brazo(1, o.fA || { ang: -6 });
  g += '<rect x="-10" y="-186" width="20" height="18" fill="#FFF" stroke="#000" stroke-width="6"/>';
  if (o.fem) g += '<circle cx="-8" cy="-216" r="50" fill="#000"/><path d="M-50 -200 Q-60 -150 -30 -128 L-24 -190 Z" fill="#000"/>';
  g += '<circle cx="0" cy="-218" r="38" fill="#FFF" stroke="#000" stroke-width="7"/>';
  g += o.fem ? '<path d="M-39 -214 A39 39 0 0 1 39 -224 Q8 -246 -39 -214 Z" fill="#000"/>' : '<path d="M-39 -218 A39 39 0 0 1 39 -224 L26 -240 Q-4 -250 -34 -238 Z" fill="#000"/>';
  if (tipo === "dueno") g += '<path d="M2 -202 Q18 -212 36 -202 Q20 -194 2 -202 Z" fill="#000"/>';
  g += cara(o.emo) + '</g>';
  g += '</g>' + (o.entra ? '</g>' : "");
  return g;
}
function burbuja(x, y, c, d) {
  const cont = (typeof c === "string" && ICONOS[c]) ? iconoEn(c, x - 34, y - 36, 68)
    : '<text x="' + x + '" y="' + (y + 18) + '" text-anchor="middle" font-family="\'Oswald\',Arial,sans-serif" font-weight="700" font-size="56" fill="#000">' + c + '</text>';
  return '<g class="burbuja" style="animation-delay:' + d + 's"><rect x="' + (x - 74) + '" y="' + (y - 52) + '" width="148" height="104" rx="18" fill="#FFF" stroke="#000" stroke-width="7"/>' +
    '<polygon points="' + (x - 24) + ',' + (y + 50) + ' ' + (x - 6) + ',' + (y + 84) + ' ' + (x + 14) + ',' + (y + 50) + '" fill="#FFF" stroke="#000" stroke-width="7" stroke-linejoin="round"/>' +
    '<rect x="' + (x - 28) + '" y="' + (y + 46) + '" width="40" height="10" fill="#FFF"/>' + cont + '</g>';
}
function mostrador(x, w) {
  return '<g><rect x="' + x + '" y="722" width="' + w + '" height="138" fill="#FFF" stroke="#000" stroke-width="8"/><rect x="' + (x - 14) + '" y="706" width="' + (w + 28) + '" height="26" rx="5" fill="#000"/>' +
    '<path d="M' + (x + 20) + ' 760 H' + (x + w - 20) + ' M' + (x + 20) + ' 800 H' + (x + w - 20) + '" stroke="#000" stroke-width="5" stroke-dasharray="14 10"/></g>';
}
function arteActo(n) {
  let a = "";
  if (n === 0) {
    a += fig({ x: 430, s: 1.3, tipo: "cliente", mochila: true, emo: "triste", entra: 420, fA: { ang: 10, anim: [4, 16, 4], dur: 2 } });
    a += fig({ x: 980, flip: true, tipo: "dueno", emo: "enojo", fA: { ang: 100, anim: [96, 112, 96], dur: 1.1 } });
    a += mostrador(840, 270);
    a += burbuja(900, 410, "puerta", 1.6) + burbuja(470, 410, "?", 3.8);
  } else if (n === 1) {
    a += fig({ x: 420, s: 1.3, tipo: "cliente", emo: "preocupado" });
    a += fig({ x: 800, s: 1.3, tipo: "artista", fem: true, emo: "neutro", fA: { ang: -75, anim: [-82, -52, -82], dur: 1.6, mano: "folleto" } });
    a += fig({ x: 1180, flip: true, s: 1.3, tipo: "cliente", emo: "triste" });
    a += burbuja(840, 410, "folleto", 1) + burbuja(440, 420, "?", 3.2) + burbuja(1160, 420, "...", 4.8);
  } else if (n === 2) {
    [450, 800, 1150].forEach(function (x, k) {
      a += fig({ x: x, flip: k === 2, s: 1.3, tipo: k === 1 ? "artista" : "cliente", fem: k === 1, emo: "preocupado", fA: { ang: -42, anim: [-48, -30, -48], dur: 0.6 + k * 0.15 } });
      a += iconoEn("laptop", x + (k === 2 ? -150 : 20), 690, 130);
    });
    a += burbuja(450, 410, "sobre", 1) + burbuja(800, 410, "...", 2.8) + burbuja(1150, 410, "?", 4.6);
  } else if (n === 3) {
    a += fig({ x: 560, s: 1.3, tipo: "artista", emo: "neutro", fA: { ang: -100, anim: [-110, -40, -110], dur: 1 } });
    a += fig({ x: 1040, flip: true, s: 1.3, tipo: "cliente", fem: true, emo: "enojo", fA: { ang: -100, anim: [-40, -110, -40], dur: 1.2 } });
    a += burbuja(560, 410, "megafono", 1) + burbuja(1040, 410, "?", 3) + burbuja(560, 410, "!", 5.2) + burbuja(1040, 410, "...", 7);
  } else if (n === 4) {
    a += fig({ x: 800, s: 1.3, tipo: "artista", fem: true, emo: "triste", fA: { ang: -52, anim: [-58, -44, -58], dur: 1.8, mano: "telefono" }, bA: { ang: 150 } });
    a += mostrador(630, 340);
    a += '<g transform="rotate(-6 700 700)"><rect x="660" y="660" width="80" height="48" fill="#FFF" stroke="#000" stroke-width="5"/><path d="M670 676 H730 M670 690 H716" stroke="#000" stroke-width="4"/></g>';
    a += '<g transform="rotate(5 880 700)"><rect x="850" y="662" width="80" height="48" fill="#FFF" stroke="#000" stroke-width="5"/><path d="M860 678 H920 M860 692 H906" stroke="#000" stroke-width="4"/></g>';
    a += burbuja(800, 410, "...", 1) + burbuja(800, 410, "sobre", 3.6) + burbuja(560, 480, "?", 6);
  } else if (n === 5) {
    a += '<g><rect x="1180" y="540" width="300" height="320" fill="#000"/><rect x="1226" y="600" width="130" height="90" fill="#FFF" stroke="#000" stroke-width="5"/><path d="M1226 600 L1356 690 M1356 600 L1226 690" stroke="#000" stroke-width="6"/></g>';
    a += '<rect x="520" y="756" width="330" height="26" rx="6" fill="#000"/><rect x="540" y="782" width="16" height="78" fill="#000"/><rect x="814" y="782" width="16" height="78" fill="#000"/>';
    a += fig({ x: 700, s: 1.3, tipo: "artista", emo: "cansado", bob: 9, bobDur: 3.2, fA: { ang: -40, anim: [-46, -14, -46], dur: 0.7 } });
    a += '<g><animateTransform attributeName="transform" type="translate" values="0 0;0 46" dur="1.5s" repeatCount="indefinite"/><path d="M770 520 q12 20 0 30 q-12 -10 0 -30 Z" fill="#FFF" stroke="#000" stroke-width="5"><animate attributeName="opacity" values="1;0" dur="1.5s" repeatCount="indefinite"/></path></g>';
    a += burbuja(700, 400, "Zzz", 1) + burbuja(1020, 420, "mascarilla", 3.6);
  } else if (n === 6) {
    a += fig({ x: 520, s: 1.3, tipo: "artista", fem: true, emo: "triste", fA: { ang: -45, anim: [-50, -32, -50], dur: 0.5 } });
    a += fig({ x: 980, flip: true, s: 1.3, tipo: "cliente", emo: "burla", bob: -9, bobDur: 0.5, fA: { ang: 50, anim: [40, 70, 40], dur: 0.5 } });
    a += fig({ x: 1380, flip: true, s: 1.3, tipo: "dueno", emo: "neutro", fA: { ang: 30, anim: [20, 62, 20], dur: 1.6 }, bA: { ang: -30, anim: [-20, -62, -20], dur: 1.6 } });
    a += burbuja(980, 410, "JA JA", 1) + burbuja(520, 420, "...", 2.8) + burbuja(1380, 420, "?", 4.6);
  }
  return '<g id="acto">' + a + '</g>';
}

/* ---------- Dibujo de la escena ---------- */
function mostrarAviso(texto) {
  aviso.textContent = texto;
  aviso.classList.add("visible");
  clearTimeout(temporizadorAviso);
  temporizadorAviso = setTimeout(function () { aviso.classList.remove("visible"); }, 1800);
}

function dibujarLuces(luces) {
  const firma = JSON.stringify(luces || []);
  if (firma === firmaLuces) return;
  firmaLuces = firma;
  capaLuces.innerHTML = "";
  (luces || []).forEach(function (l) {
    const d = document.createElement("div");
    d.className = "luz " + (l.tipo === "neon" ? "neon" : "lampara");
    d.style.left = l.x + "%"; d.style.top = l.y + "%"; d.style.width = (2 * l.r) + "%";
    d.style.background = "radial-gradient(circle, " + l.color + " 0%, transparent 68%)";
    capaLuces.appendChild(d);
  });
}

function dibujarProps(hotspots, hayImagen) {
  const firma = hayImagen ? "" : JSON.stringify(hotspots || []);
  if (firma === firmaProps) return;
  firmaProps = firma;
  capaProps.innerHTML = "";
  if (hayImagen) return;
  (hotspots || []).forEach(function (h, n) {
    const p = document.createElement("div");
    p.className = "prop";
    p.innerHTML = icono(h.icono);
    p.style.left = h.x + "%"; p.style.top = h.y + "%"; p.style.width = (2 * h.r) + "%";
    p.style.animationDelay = (n * 0.5) + "s";
    capaProps.appendChild(p);
  });
}

function dibujarZonas() {
  capaZonas.innerHTML = "";
  const encontrados = new Set(args.encontrados || []);
  (args.hotspots || []).forEach(function (h) {
    const z = document.createElement("div");
    z.className = "zona";
    z.style.left = h.x + "%"; z.style.top = h.y + "%"; z.style.width = (2 * h.r) + "%";
    z.setAttribute("role", "button"); z.setAttribute("tabindex", "0"); z.setAttribute("aria-label", h.nombre);
    if (encontrados.has(h.k)) {
      z.classList.add("hallado");
      if (!primera && !hallados.has(h.k)) z.classList.add("nuevo");
    } else if (args.ayuda) {
      z.classList.add("ayuda");
    }
    const e = document.createElement("div");
    e.className = "etiqueta"; e.textContent = h.nombre;
    z.appendChild(e);
    z.addEventListener("keydown", function (ev) {
      if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); activar(h.k); }
    });
    capaZonas.appendChild(z);
  });
  hallados = encontrados;
}

function dibujar() {
  const a = args;
  marco.style.aspectRatio = String(a.proporcion || 16 / 9);
  marco.setAttribute("aria-label", a.alt || "Escena");
  const hayImagen = !!a.imagen;
  if (hayImagen) {
    if (ultimaImagen !== a.imagen) { img.src = a.imagen; ultimaImagen = a.imagen; }
    img.style.display = "block"; arte.style.display = "none";
  } else {
    img.style.display = "none"; arte.style.display = "block";
    const firma = a.modo + "|" + (a.neon || "") + "|" + (a.acto == null ? "" : a.acto) + "|" + (a.flash ? a.flash.length : 0);
    if (firma !== firmaArte) {
      firmaArte = firma;
      arte.innerHTML = a.modo === "exterior" ? arteExterior(a.neon, a.flash) : arteInterior(a.flash) + (a.acto != null ? arteActo(a.acto) : "");
      if (reducir && arte.pauseAnimations) { try { arte.pauseAnimations(); } catch (er) {} }
    }
  }
  entrar.style.display = (a.modo === "exterior" && a.puerta) ? "block" : "none";
  dibujarProps(a.hotspots, hayImagen);
  dibujarLuces(hayImagen ? a.luces : []);
  marco.classList.toggle("modo-calibracion", !!a.calibracion);
  dibujarZonas();
  coord.style.display = a.calibracion ? "block" : "none";
  if (a.calibracion && !coord.textContent) coord.textContent = "Toca la imagen para ver x, y";
  primera = false;
  ajustar();
}

/* ---------- Interacción ---------- */
function activar(k) {
  if (!args || args.modo === "exterior") return;
  if (hallados.has(k)) { mostrarAviso("Ya encontraste este objeto."); return; }
  sonidoAcierto();
  mostrarAviso("¡Pista encontrada!");
  enviar("streamlit:setComponentValue", { value: { k: k, t: Date.now() }, dataType: "json" });
}

const entrar = document.getElementById("entrar");
entrar.addEventListener("click", function () {
  enviar("streamlit:setComponentValue", { value: { k: "entrar", t: Date.now() }, dataType: "json" });
  try { tonoEntrar(); } catch (e) {}
});
function tonoEntrar() { if (args && args.sonido) { tono(330, 330, 0.12, "sine", 0.12, 0); tono(494, 494, 0.12, "sine", 0.12, 0.1); tono(659, 659, 0.22, "sine", 0.12, 0.2); } }
mundo.addEventListener("click", function (ev) {
  if (!args) return;
  const r = mundo.getBoundingClientRect();
  const px = (ev.clientX - r.left) / r.width * 100;
  const py = (ev.clientY - r.top) / r.height * 100;
  if (args.calibracion) {
    coord.style.display = "block";
    coord.textContent = "x = " + Math.round(px) + ", y = " + Math.round(py);
  }
  if (args.modo === "exterior") return;
  let k = -1;
  (args.hotspots || []).forEach(function (h) {
    const dx = (px - h.x) / 100 * r.width;
    const dy = (py - h.y) / 100 * r.height;
    const radio = h.r / 100 * r.width * 1.15;
    if (k < 0 && dx * dx + dy * dy <= radio * radio) k = h.k;
  });
  if (k >= 0) activar(k);
  else { sonidoFallo(); mostrarAviso("Ahí no hay nada. Sigue buscando."); }
});

/* ---------- Partículas flotantes (motas de tinta / polvo) ---------- */
let particulas = [];
function nuevaParticula(inicio) {
  return { x: Math.random() * lienzo.width, y: inicio ? Math.random() * lienzo.height : lienzo.height + 10,
           r: 1 + Math.random() * 2.2, vy: 0.15 + Math.random() * 0.4, vx: (Math.random() - 0.5) * 0.25,
           a: 0.2 + Math.random() * 0.3 };
}
function ajustarLienzo() {
  lienzo.width = marco.clientWidth; lienzo.height = marco.clientHeight;
  marco.style.setProperty("--u", (marco.clientWidth / 100) + "px");
  particulas = Array.from({ length: 26 }, function () { return nuevaParticula(true); });
}
function bucle() {
  pincel.clearRect(0, 0, lienzo.width, lienzo.height);
  particulas.forEach(function (p) {
    p.y -= p.vy; p.x += p.vx + Math.sin(p.y / 40) * 0.15;
    if (p.y < -10) Object.assign(p, nuevaParticula(false));
    pincel.beginPath();
    pincel.fillStyle = "rgba(0,0,0," + p.a + ")";
    pincel.arc(p.x, p.y, p.r, 0, 6.2832);
    pincel.fill();
  });
  requestAnimationFrame(bucle);
}

function ajustar() {
  enviar("streamlit:setFrameHeight", { height: Math.ceil(marco.getBoundingClientRect().height) + 16 });
}
new ResizeObserver(function () { ajustarLienzo(); ajustar(); }).observe(marco);

window.addEventListener("message", function (e) {
  if (!e.data || e.data.type !== "streamlit:render") return;
  args = e.data.args;
  dibujar();
});

enviar("streamlit:componentReady", { apiVersion: 1 });
ajustarLienzo();
if (!reducir) bucle();
</script>
</body>
</html>
"""

HTML_PROGRESO = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Progreso</title>
<style>
  html, body { margin: 0; padding: 0; background: transparent; overflow: hidden; font-family: Arial, Helvetica, sans-serif; }
  svg { width: 100%; height: auto; display: block; }
  .txt { font-weight: 800; fill: #000; letter-spacing: .04em; }
</style>
</head>
<body>
<svg id="lienzo" viewBox="0 0 800 270" role="img" aria-label="Progreso">
  <defs>
    <linearGradient id="piel" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#F6DDC6"/>
      <stop offset="1" stop-color="#E7BC98"/>
    </linearGradient>
    <linearGradient id="cobre" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#111"/><stop offset=".5" stop-color="#5A5A5A"/><stop offset="1" stop-color="#111"/>
    </linearGradient>
    <linearGradient id="plata" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#8E959B"/><stop offset=".5" stop-color="#F1F3F4"/><stop offset="1" stop-color="#8E959B"/>
    </linearGradient>
    <filter id="sombra" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity=".35"/>
    </filter>
  </defs>

  <!-- Piel: fondo claro, así se ve sobre cualquier tema (claro u oscuro) -->
  <rect x="3" y="3" width="794" height="264" rx="22" fill="#FFFFFF" stroke="#000" stroke-width="5"/>
  <rect x="14" y="14" width="772" height="242" rx="14" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="10 8"/>
  <text id="titulo" class="txt" x="32" y="46" font-size="21">Progreso</text>
  <text id="etapa" class="txt" x="768" y="46" font-size="18" text-anchor="end" fill="#000" style="fill:#000">0%</text>

  <!-- 1) Stencil: el papel de transferencia (morado), ya impreso sobre la piel -->
  <path id="stencilAncho" fill="none" stroke="#BDBDBD" stroke-opacity=".7" stroke-width="18" stroke-linecap="round"/>
  <path id="stencil" fill="none" stroke="#555" stroke-width="3.5" stroke-dasharray="2 9" stroke-linecap="round"/>

  <!-- 2) Piel irritada y 3) Tinta: se dibujan detrás de la máquina -->
  <path id="rojo" fill="none" stroke="#888" stroke-opacity=".35" stroke-width="15" stroke-linecap="round"/>
  <path id="tinta" fill="none" stroke="#111111" stroke-width="7" stroke-linecap="round"/>

  <g id="marcas"></g>
  <g id="chispas"></g>

  <!-- Máquina de tatuar: la punta de la aguja está en (0,0) -->
  <g id="maquina" filter="url(#sombra)">
    <g id="cuerpo" transform="scale(.78)">
      <g transform="rotate(-14)">
        <line x1="0" y1="0" x2="0" y2="-16" stroke="#555" stroke-width="2.4"/>
        <path d="M -5 -16 L 5 -16 L 8 -50 L -8 -50 Z" fill="url(#plata)" stroke="#222" stroke-width="2"/>
        <rect x="-10" y="-60" width="20" height="12" rx="3" fill="#000" stroke="#111" stroke-width="2"/>
        <rect x="-20" y="-94" width="12" height="36" rx="3" fill="url(#cobre)" stroke="#222" stroke-width="2"/>
        <rect x="8" y="-94" width="12" height="36" rx="3" fill="url(#cobre)" stroke="#222" stroke-width="2"/>
        <rect x="-26" y="-100" width="52" height="9" rx="3" fill="#000" stroke="#222" stroke-width="2"/>
        <rect x="-4" y="-120" width="8" height="22" fill="#000"/>
        <circle cx="0" cy="-122" r="5" fill="#000" stroke="#222" stroke-width="2"/>
        <path d="M 0 -126 C 6 -150, 50 -140, 75 -170" fill="none" stroke="#222" stroke-width="4" stroke-linecap="round"/>
      </g>
    </g>
  </g>
</svg>

<script>
function enviar(tipo, datos) {
  window.parent.postMessage(Object.assign({ isStreamlitMessage: true, type: tipo }, datos), "*");
}
enviar("streamlit:componentReady", { apiVersion: 1 });
const NS = "http://www.w3.org/2000/svg";
const lienzo = document.getElementById("lienzo");
const reducir = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

/* Un trazo ondulado que recorre toda la barra (el "diseño" del stencil) */
const D = "M 40 200 C 120 150, 180 250, 270 200 S 430 150, 520 200 S 680 250, 760 200";
["stencilAncho", "stencil", "rojo", "tinta"].forEach(function (id) { document.getElementById(id).setAttribute("d", D); });
const trazo = document.getElementById("stencil");
const L = trazo.getTotalLength();
const tinta = document.getElementById("tinta");
const rojo = document.getElementById("rojo");
const maquina = document.getElementById("maquina");
const grupoMarcas = document.getElementById("marcas");
const chispas = document.getElementById("chispas");

let TOTAL = 7;
let marcas = [];
let sonido = true;
let ctx = null;
let ultimoAhora = null;
let animando = null;

function crearMarcas() {
  grupoMarcas.innerHTML = "";
  marcas = [];
  for (let k = 1; k <= TOTAL; k++) {
    const p = trazo.getPointAtLength(L * k / TOTAL);
    const g = document.createElementNS(NS, "g");
    const c = document.createElementNS(NS, "circle");
    c.setAttribute("cx", p.x); c.setAttribute("cy", p.y); c.setAttribute("r", 13);
    c.setAttribute("fill", "#FFFFFF"); c.setAttribute("stroke", "#111"); c.setAttribute("stroke-width", 3);
    const t = document.createElementNS(NS, "text");
    t.setAttribute("x", p.x); t.setAttribute("y", p.y + 5); t.setAttribute("text-anchor", "middle");
    t.setAttribute("font-size", 15); t.setAttribute("font-weight", 800); t.setAttribute("fill", "#111");
    t.textContent = String(k);
    g.appendChild(c); g.appendChild(t); grupoMarcas.appendChild(g);
    marcas.push({ c: c, t: t, f: k / TOTAL });
  }
}

function pintarMarcas(f) {
  marcas.forEach(function (m) {
    const lista = f >= m.f - 1e-6;
    m.c.setAttribute("fill", lista ? "#111111" : "#FFFFFF");
    m.t.setAttribute("fill", lista ? "#FFFFFF" : "#111111");
    m.t.textContent = lista ? "✓" : String(Math.round(m.f * TOTAL));
  });
}

function colocar(f, vibra) {
  f = Math.max(0, Math.min(1, f));
  const dash = (L * f) + " " + (L + 20);
  tinta.style.strokeDasharray = f <= 0 ? "0 " + (L + 20) : dash;
  rojo.style.strokeDasharray = tinta.style.strokeDasharray;
  const p = trazo.getPointAtLength(L * f);
  const subida = vibra ? -Math.abs(Math.sin(performance.now() / 22)) * 4 : 0;
  const lado = vibra ? Math.sin(performance.now() / 17) * 0.8 : 0;
  maquina.setAttribute("transform", "translate(" + (p.x + lado).toFixed(1) + "," + (p.y + subida).toFixed(1) + ")");
  pintarMarcas(f);
  return p;
}

/* Salpicaduras de tinta que salen de la aguja */
function salpicar(p) {
  for (let n = 0; n < 2; n++) {
    const c = document.createElementNS(NS, "circle");
    c.setAttribute("cx", p.x + (Math.random() - 0.5) * 6);
    c.setAttribute("cy", p.y + (Math.random() - 0.5) * 4);
    c.setAttribute("r", 1 + Math.random() * 1.8);
    c.setAttribute("fill", "#111");
    c.style.transition = "transform .45s ease-out, opacity .45s ease-out";
    chispas.appendChild(c);
    const dx = (Math.random() - 0.5) * 26, dy = -6 - Math.random() * 16;
    requestAnimationFrame(function () { c.style.transform = "translate(" + dx + "px," + dy + "px)"; c.style.opacity = "0"; });
    setTimeout(function () { if (c.parentNode) c.parentNode.removeChild(c); }, 520);
  }
}

/* Sonido de máquina: zumbido grave con vibración (se genera, sin archivos) */
function zumbido(dur) {
  if (!sonido) return;
  try {
    if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
    if (ctx.state === "suspended") ctx.resume().catch(function () {});
    const t0 = ctx.currentTime, t1 = t0 + dur;
    const o1 = ctx.createOscillator(), o2 = ctx.createOscillator(), lfo = ctx.createOscillator();
    const lfoGan = ctx.createGain(), filtro = ctx.createBiquadFilter(), g = ctx.createGain();
    o1.type = "sawtooth"; o1.frequency.value = 118;
    o2.type = "square"; o2.frequency.value = 236;
    lfo.frequency.value = 38; lfoGan.gain.value = 9;
    lfo.connect(lfoGan); lfoGan.connect(o1.frequency); lfoGan.connect(o2.frequency);
    filtro.type = "lowpass"; filtro.frequency.value = 700;
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.exponentialRampToValueAtTime(0.09, t0 + 0.12);
    g.gain.setValueAtTime(0.09, Math.max(t0 + 0.13, t1 - 0.2));
    g.gain.exponentialRampToValueAtTime(0.0001, t1);
    o1.connect(filtro); o2.connect(filtro); filtro.connect(g); g.connect(ctx.destination);
    [o1, o2, lfo].forEach(function (o) { o.start(t0); o.stop(t1 + 0.05); });
  } catch (e) { /* si el navegador bloquea el audio, se sigue sin sonido */ }
}
function campanita() {
  if (!sonido || !ctx) return;
  try {
    [660, 880, 1175].forEach(function (f, i) {
      const o = ctx.createOscillator(), g = ctx.createGain(), t = ctx.currentTime + i * 0.12;
      o.type = "sine"; o.frequency.value = f;
      g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.1, t + 0.02);
      g.gain.exponentialRampToValueAtTime(0.0001, t + 0.35);
      o.connect(g); g.connect(ctx.destination); o.start(t); o.stop(t + 0.4);
    });
  } catch (e) {}
}

function animar(antes, ahora, dur) {
  if (animando) cancelAnimationFrame(animando);
  const inicio = performance.now();
  let ultimaSalpicadura = 0;
  zumbido(dur);
  function paso(ahoraMs) {
    const t = Math.min(1, (ahoraMs - inicio) / (dur * 1000));
    const suave = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
    const f = antes + (ahora - antes) * suave;
    const p = colocar(f, t < 1);
    if (ahoraMs - ultimaSalpicadura > 45 && t < 1) { salpicar(p); ultimaSalpicadura = ahoraMs; }
    if (t < 1) { animando = requestAnimationFrame(paso); }
    else { colocar(ahora, false); animando = null; if (ahora >= 1) campanita(); }
  }
  animando = requestAnimationFrame(paso);
}

function ajustarAltura() {
  enviar("streamlit:setFrameHeight", { height: Math.ceil(lienzo.getBoundingClientRect().height) + 4 });
}
new ResizeObserver(ajustarAltura).observe(lienzo);

window.addEventListener("message", function (e) {
  if (!e.data || e.data.type !== "streamlit:render") return;
  const a = e.data.args || {};
  TOTAL = a.total || 7;
  sonido = !!a.sonido;
  if (!marcas.length || marcas.length !== TOTAL) crearMarcas();
  const hechos = a.hechos || 0;
  const antes = Math.min(1, (a.antes || 0) / TOTAL), ahora = Math.min(1, hechos / TOTAL);
  const texto = "Progreso: " + hechos + " de " + TOTAL + " derechos";
  document.getElementById("titulo").textContent = texto;
  document.getElementById("etapa").textContent = Math.round(ahora * 100) + "%";
  lienzo.setAttribute("aria-label", texto);
  if (ultimoAhora === ahora) return;   // ya está dibujado así: no repetir la animación
  ultimoAhora = ahora;
  if (reducir || antes === ahora) { colocar(ahora, false); }
  else { colocar(antes, false); animar(antes, ahora, 2.2); }
});

enviar("streamlit:componentReady", { apiVersion: 1 });
crearMarcas();
colocar(0, false);
ajustarAltura();
</script>
</body>
</html>
"""

HTML_DERECHOS = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Derechos</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Pirata+One&family=Oswald:wght@500;700&display=swap" rel="stylesheet">
<style>
  html, body { margin: 0; padding: 0; background: transparent; overflow: hidden; font-family: 'Oswald', Arial, sans-serif; }
  #raiz { padding: 18px 14px 14px 18px; }

  /* Cuadrícula de tarjetas */
  #grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 26px 22px; }
  @media (max-width: 820px) { #grid { grid-template-columns: repeat(2, 1fr); } }
  @media (max-width: 520px) { #grid { grid-template-columns: 1fr; } }

  .tarjeta {
    position: relative; background: #FFF; border: 5px solid #000; border-radius: 18px; padding: 14px 12px 14px 12px;
    box-shadow: 0 0 0 3px #FFF, 8px 9px 0 3px rgba(255, 255, 255, .30); cursor: pointer; outline: none;
    transition: transform .15s ease, box-shadow .15s ease; animation: entra .55s cubic-bezier(.2, .9, .3, 1.2) both;
  }
  .tarjeta:hover, .tarjeta:focus-visible { transform: translate(-3px, -4px) rotate(-.6deg); box-shadow: 0 0 0 3px #FFF, 12px 13px 0 3px rgba(255, 255, 255, .55); }
  .tarjeta.hecho { background: #FFF; }
  .num { position: absolute; left: -14px; top: -14px; width: 42px; height: 42px; border-radius: 50%; background: #000; color: #FFF; border: 4px solid #FFF;
         display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 20px; z-index: 2; }
  .listo { position: absolute; right: -10px; top: -14px; background: #000; color: #FFF; border: 4px solid #FFF; border-radius: 999px; padding: 4px 14px;
           font-weight: 700; letter-spacing: .12em; font-size: 14px; z-index: 2; }
  .tarjeta svg, .tarjeta img.propio { display: block; width: 100%; height: auto; }
  .tarjeta img.propio { max-height: 250px; object-fit: contain; }
  .jugar {
    display: block; width: 100%; margin-top: 12px; box-sizing: border-box; background: #000; color: #FFF; border: 4px solid #000; border-radius: 12px;
    text-align: center; font: 700 26px "Oswald", Arial, sans-serif; letter-spacing: .16em; text-transform: uppercase; padding: 16px 0 14px 0;
    box-shadow: 0 6px 0 #8A8A8A; cursor: pointer; transition: transform .1s, box-shadow .1s;
  }
  .tarjeta:hover .jugar, .jugar:focus-visible { transform: translateY(2px); box-shadow: 0 3px 0 #8A8A8A; }
  .jugar.repasar { background: #FFF; color: #000; }

  /* Un solo logo grande */
  #uno { max-width: 600px; margin: 0 auto; }
  #uno svg, #uno img { display: block; width: 100%; height: auto; }
  #uno .marco { background: #FFF; border: 5px solid #000; border-radius: 18px; box-shadow: 0 0 0 3px #FFF; padding: 12px; }
  #uno img { max-height: 380px; object-fit: contain; }

  @keyframes entra { from { opacity: 0; transform: translateY(14px) scale(.96); } to { opacity: 1; transform: none; } }
  @keyframes brilla { 0%, 100% { opacity: 1; } 50% { opacity: .35; } }
  .chispa { animation: brilla 2.6s ease-in-out infinite; }
  @media (prefers-reduced-motion: reduce) { .tarjeta, .chispa, #uno { animation: none !important; } .tarjeta { transition: none; } }
</style>
</head>
<body>
<div id="raiz"></div>

<script>
function enviar(tipo, datos) {
  window.parent.postMessage(Object.assign({ isStreamlitMessage: true, type: tipo }, datos), "*");
}
enviar("streamlit:componentReady", { apiVersion: 1 });
const raiz = document.getElementById("raiz");
const reducir = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
let args = null, sonido = false, ctx = null, firma = "";

function blip() {
  if (!sonido) return;
  try {
    if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
    if (ctx.state === "suspended") ctx.resume().catch(function () {});
    const t = ctx.currentTime, o = ctx.createOscillator(), g = ctx.createGain();
    o.type = "square"; o.frequency.setValueAtTime(330, t); o.frequency.exponentialRampToValueAtTime(660, t + 0.09);
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.07, t + 0.01); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.14);
    o.connect(g); g.connect(ctx.destination); o.start(t); o.stop(t + 0.16);
  } catch (e) {}
}

/* ---------- Datos de cada logo: línea pequeña, nombre (1 o 2 líneas) ---------- */
const LOGOS = [
  ["EL DERECHO A TENER", ["DERECHOS"]],
  ["DERECHO A LA", ["EDUCACIÓN"]],
  ["DERECHO AL ACCESO A LA", ["INFORMACIÓN"]],
  ["DERECHO A LA", ["PARTICIPACIÓN", "POLÍTICA"]],
  ["DERECHO AL ACCESO A LA", ["JUSTICIA"]],
  ["DERECHO AL", ["TRABAJO"]],
  ["DERECHO A LA", ["DIGNIDAD"]]
];

/* ---------- Emblemas de tatuaje tradicional (caja de 200 x 170) ---------- */
const T = 'stroke="#000" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"';
const EMBLEMAS = [
  /* 0 - Corazón atravesado por una daga: el primer derecho */
  '<path d="M100 156 C16 100 24 34 68 34 C88 34 100 46 100 60 C100 46 112 34 132 34 C176 34 184 100 100 156 Z" fill="#FFF" ' + T + '/>' +
  '<path d="M44 58 C34 84 48 112 82 138" fill="none" stroke="#000" stroke-width="10" stroke-linecap="round"/>' +
  '<path d="M150 56 C158 72 156 92 146 110" fill="none" stroke="#000" stroke-width="4" stroke-linecap="round"/>' +
  '<circle cx="100" cy="8" r="9" fill="#000"/><rect x="95" y="14" width="10" height="20" fill="#000"/>' +
  '<rect x="62" y="30" width="76" height="13" rx="6" fill="#000" stroke="#FFF" stroke-width="3"/>' +
  '<path d="M87 44 L113 44 L100 166 Z" fill="#000" stroke="#FFF" stroke-width="3" stroke-linejoin="round"/><path d="M100 52 V146" stroke="#FFF" stroke-width="3"/>',
  /* 1 - Libro abierto bajo una estrella: educación */
  '<path d="M100 70 C70 54 34 58 12 70 V140 C34 128 70 124 100 138 Z" fill="#FFF" ' + T + '/>' +
  '<path d="M100 70 C130 54 166 58 188 70 V140 C166 128 130 124 100 138 Z" fill="#FFF" ' + T + '/>' +
  '<path d="M28 86 C48 80 70 82 88 90 M28 104 C48 98 70 100 88 108 M28 122 C48 116 70 118 88 126 M172 86 C152 80 130 82 112 90 M172 104 C152 98 130 100 112 108 M172 122 C152 116 130 118 112 126" fill="none" stroke="#000" stroke-width="4" stroke-linecap="round"/>' +
  '<path d="M10 148 C40 136 72 136 100 150 C128 136 160 136 190 148" fill="none" stroke="#000" stroke-width="7" stroke-linecap="round"/>' +
  '<polygon points="100,2 109,24 133,24 114,38 121,60 100,46 79,60 86,38 67,24 91,24" fill="#000" stroke="#000" stroke-width="3" stroke-linejoin="round"/>' +
  '<g stroke="#000" stroke-width="5" stroke-linecap="round"><path d="M52 20 L38 12 M148 20 L162 12 M44 44 L28 44 M156 44 L172 44"/></g>',
  /* 2 - Ojo con rayos: acceso a la información */
  '<path d="M8 96 Q100 14 192 96 Q100 178 8 96 Z" fill="#FFF" ' + T + '/>' +
  '<circle cx="100" cy="96" r="36" fill="#000"/><circle cx="100" cy="96" r="15" fill="#FFF"/><circle cx="114" cy="82" r="7" fill="#FFF"/>' +
  '<g stroke="#000" stroke-width="6" stroke-linecap="round"><path d="M100 4 V24 M50 12 L58 30 M150 12 L142 30 M14 40 L30 52 M186 40 L170 52"/></g>' +
  '<path d="M30 130 Q44 146 62 150 M170 130 Q156 146 138 150" fill="none" stroke="#000" stroke-width="5" stroke-linecap="round"/>',
  /* 3 - Megáfono: participación política */
  '<path d="M34 72 L132 28 V140 L34 106 Z" fill="#FFF" ' + T + '/>' +
  '<rect x="14" y="68" width="26" height="44" rx="7" fill="#000"/>' +
  '<ellipse cx="136" cy="84" rx="17" ry="58" fill="#000" stroke="#000" stroke-width="3"/>' +
  '<path d="M48 108 L62 152 H88 L78 120" fill="#000"/>' +
  '<path d="M52 66 L120 40 M52 80 L120 70" fill="none" stroke="#000" stroke-width="4" stroke-linecap="round"/>' +
  '<path d="M162 54 Q184 84 162 114" fill="none" stroke="#000" stroke-width="7" stroke-linecap="round"/>' +
  '<path d="M178 34 Q212 84 178 134" fill="none" stroke="#000" stroke-width="7" stroke-linecap="round"/>',
  /* 4 - Balanza: acceso a la justicia */
  '<path d="M100 24 V146" stroke="#000" stroke-width="9" stroke-linecap="round"/><circle cx="100" cy="14" r="11" fill="#000"/>' +
  '<path d="M22 52 Q100 38 178 52" fill="none" stroke="#000" stroke-width="9" stroke-linecap="round"/>' +
  '<path d="M22 52 L6 112 M22 52 L42 112 M178 52 L158 112 M178 52 L194 112" fill="none" stroke="#000" stroke-width="4" stroke-linecap="round"/>' +
  '<path d="M0 112 Q24 142 48 112 Z" fill="#000" stroke="#000" stroke-width="5" stroke-linejoin="round"/>' +
  '<path d="M152 112 Q176 142 200 112 Z" fill="#000" stroke="#000" stroke-width="5" stroke-linejoin="round"/>' +
  '<path d="M64 156 L74 132 H126 L136 156 Z" fill="#000"/><rect x="52" y="154" width="96" height="12" rx="4" fill="#000"/>',
  /* 5 - Martillo y llave cruzados: derecho al trabajo */
  '<g transform="translate(100 88) rotate(45)"><rect x="-8" y="-70" width="16" height="148" rx="7" fill="#FFF" ' + T + '/>' +
  '<rect x="-34" y="-82" width="68" height="34" rx="6" fill="#000" stroke="#000" stroke-width="5"/><path d="M-34 -66 H34" stroke="#FFF" stroke-width="3"/></g>' +
  '<g transform="translate(100 88) rotate(-45)"><rect x="-8" y="-50" width="16" height="128" rx="7" fill="#FFF" ' + T + '/>' +
  '<circle cx="0" cy="-64" r="26" fill="#FFF" ' + T + '/><rect x="-9" y="-96" width="18" height="34" fill="#FFF"/>' +
  '<path d="M-9 -92 V-66 H9 V-92" fill="none" stroke="#000" stroke-width="6" stroke-linejoin="round"/></g>' +
  '<circle cx="100" cy="88" r="9" fill="#000" stroke="#FFF" stroke-width="3"/>',
  /* 6 - Rosa: dignidad */
  '<path d="M100 108 V162" stroke="#000" stroke-width="10" stroke-linecap="round"/>' +
  '<path d="M100 134 C132 114 160 124 164 142 C138 154 112 150 100 134 Z" fill="#000"/>' +
  '<path d="M100 146 C72 128 46 138 40 154 C64 166 90 162 100 146 Z" fill="#000"/>' +
  '<path d="M100 118 L88 110 L98 128 Z" fill="#000"/>' +
  '<circle cx="100" cy="62" r="46" fill="#FFF" ' + T + '/>' +
  '<path d="M100 24 C136 24 146 62 118 76 C94 88 70 68 84 48 C94 36 112 42 110 58" fill="none" stroke="#000" stroke-width="6" stroke-linecap="round"/>' +
  '<path d="M60 58 C56 88 78 104 100 102 M140 58 C144 88 122 104 100 102" fill="none" stroke="#000" stroke-width="6" stroke-linecap="round"/>' +
  '<path d="M70 36 C80 28 90 26 98 28" fill="none" stroke="#000" stroke-width="4" stroke-linecap="round"/>'
];

function estrella4(x, y, r, extra) {
  return '<path ' + (extra || "") + ' d="M ' + x + ' ' + (y - r) + ' Q ' + x + ' ' + y + ' ' + (x + r) + ' ' + y + ' Q ' + x + ' ' + y + ' ' + x + ' ' + (y + r) +
         ' Q ' + x + ' ' + y + ' ' + (x - r) + ' ' + y + ' Q ' + x + ' ' + y + ' ' + x + ' ' + (y - r) + ' Z" fill="#000"/>';
}
function rombo(x, y, r) { return '<path d="M ' + x + ' ' + (y - r) + ' L ' + (x + r) + ' ' + y + ' L ' + x + ' ' + (y + r) + ' L ' + (x - r) + ' ' + y + ' Z" fill="#000"/>'; }
function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }

/* ---------- El logo completo: marco, emblema, cinta con el nombre en lettering ---------- */
function logoSolo(i, propio, ancho) {
  return '<div style="max-width:' + (ancho || 360) + 'px;margin:0 auto"><img class="propio" alt="Logo: ' + esc(LOGOS[i][1].join(" ")) + '" src="data:image/png;base64,' + propio + '" style="display:block;width:100%;height:auto"></div>';
}

function logoSVG(i, compacto, propio) {
  const pref = LOGOS[i][0], lineas = LOGOS[i][1], dos = lineas.length > 1;
  const alto = compacto ? 478 : 524;
  const dy = -150;   /* la cinta con el lettering va ENCIMA del logo */
  const mitad = Math.min(250, pref.length * 8.6 + 18);
  const lin = (320 - mitad - 96) > 20
    ? '<line x1="96" y1="50" x2="' + (320 - mitad) + '" y2="50" stroke="#000" stroke-width="3"/><line x1="' + (320 + mitad) + '" y1="50" x2="544" y2="50" stroke="#000" stroke-width="3"/>' : "";
  let nombre = "";
  lineas.forEach(function (l, n) {
    const tam = dos ? 42 : 80;
    const y = (dos ? (n === 0 ? 291 : 327) : 320) + dy;
    const ancho = Math.min(420, l.length * tam * 0.5);
    nombre += '<text x="323" y="' + (y + 3) + '" text-anchor="middle" font-family="\'Pirata One\',\'UnifrakturCook\',Georgia,serif" font-size="' + tam + '" fill="#9A9A9A" textLength="' + ancho + '" lengthAdjust="spacingAndGlyphs">' + esc(l) + '</text>' +
              '<text x="320" y="' + y + '" text-anchor="middle" font-family="\'Pirata One\',\'UnifrakturCook\',Georgia,serif" font-size="' + tam + '" fill="#000" textLength="' + ancho + '" lengthAdjust="spacingAndGlyphs">' + esc(l) + '</text>';
  });
  const barra = compacto ? "" :
    '<rect x="70" y="' + (alto - 52) + '" width="500" height="34" rx="8" fill="#000"/>' +
    '<text x="320" y="' + (alto - 27) + '" text-anchor="middle" font-family="\'Oswald\',Arial,sans-serif" font-weight="700" font-size="19" fill="#FFF" textLength="460" lengthAdjust="spacing">DERECHOS · SON TUYOS · DEFIÉNDELOS</text>';
  const tamLogo = compacto ? 262 : 270, yLogo = 190;
  const arte = propio
    ? '<image href="data:image/png;base64,' + propio + '" x="' + (320 - tamLogo / 2) + '" y="' + yLogo + '" width="' + tamLogo + '" height="' + tamLogo + '" preserveAspectRatio="xMidYMid meet"/>'
    : '<g transform="translate(' + (320 - 125) + ' ' + (yLogo + 10) + ') scale(1.25)">' + EMBLEMAS[i] + '</g>';
  return '<svg viewBox="0 0 640 ' + alto + '" role="img" aria-label="Logo: ' + esc(pref + " " + lineas.join(" ")) + '">' +
    '<rect x="4" y="4" width="632" height="' + (alto - 8) + '" rx="28" fill="#FFF" stroke="#000" stroke-width="8"/>' +
    '<rect x="18" y="18" width="604" height="' + (alto - 36) + '" rx="18" fill="none" stroke="#000" stroke-width="2.5"/>' +
    estrella4(46, 50, 15, 'class="chispa"') + estrella4(594, 50, 15, 'class="chispa" style="animation-delay:1.2s"') +
    '<text x="320" y="58" text-anchor="middle" font-family="\'Oswald\',Arial,sans-serif" font-weight="700" font-size="25" fill="#000" textLength="' + Math.min(500, pref.length * 17) + '" lengthAdjust="spacing">' + esc(pref) + '</text>' +
    lin +
    /* cinta con el nombre, encima del logo */
    '<g transform="translate(0 ' + dy + ')">' +
    '<polygon points="26,270 100,252 100,332 26,350 52,310" fill="#FFF" stroke="#000" stroke-width="7" stroke-linejoin="round"/>' +
    '<polygon points="614,270 540,252 540,332 614,350 588,310" fill="#FFF" stroke="#000" stroke-width="7" stroke-linejoin="round"/>' +
    '<path d="M96 250 Q208 232 320 250 T544 250 L544 330 Q432 348 320 330 T96 330 Z" fill="#FFF" stroke="#000" stroke-width="7" stroke-linejoin="round"/>' +
    '<polygon points="100,332 100,300 68,320" fill="#000"/><polygon points="540,332 540,300 572,320" fill="#000"/></g>' +
    nombre + arte +
    estrella4(70, 330, 13, 'class="chispa" style="animation-delay:.6s"') + estrella4(570, 330, 13, 'class="chispa" style="animation-delay:1.8s"') +
    rombo(52, 400, 7) + rombo(588, 400, 7) +
    barra + '</svg>';
}

function tituloSVG(i, propio) {
  const pref = LOGOS[i][0], lineas = LOGOS[i][1], dos = lineas.length > 1;
  let nombre = "";
  lineas.forEach(function (l, n) {
    const tam = dos ? 42 : 80, y = dos ? (n === 0 ? 291 : 327) : 320, ancho = Math.min(420, l.length * tam * 0.5);
    nombre += '<text x="323" y="' + (y + 3) + '" text-anchor="middle" font-family="\'Pirata One\',Georgia,serif" font-size="' + tam + '" fill="#9A9A9A" textLength="' + ancho + '" lengthAdjust="spacingAndGlyphs">' + esc(l) + '</text>' +
              '<text x="320" y="' + y + '" text-anchor="middle" font-family="\'Pirata One\',Georgia,serif" font-size="' + tam + '" fill="#000" textLength="' + ancho + '" lengthAdjust="spacingAndGlyphs">' + esc(l) + '</text>';
  });
  const arte = propio ? '<image href="data:image/png;base64,' + propio + '" x="20" y="22" width="156" height="156" preserveAspectRatio="xMidYMid meet"/>'
                      : '<g transform="translate(14 22) scale(.7)">' + EMBLEMAS[i] + '</g>';
  return '<svg viewBox="0 0 640 200" role="img" aria-label="' + esc(pref + " " + lineas.join(" ")) + '">' +
    '<rect x="4" y="4" width="632" height="192" rx="24" fill="#FFF" stroke="#000" stroke-width="8"/>' + arte +
    '<text x="408" y="44" text-anchor="middle" font-family="\'Oswald\',Arial,sans-serif" font-weight="700" font-size="21" fill="#000" textLength="' + Math.min(400, pref.length * 14) + '" lengthAdjust="spacing">' + esc(pref) + '</text>' +
    '<g transform="translate(176 -90) scale(.72)">' +
    '<polygon points="26,270 100,252 100,332 26,350 52,310" fill="#FFF" stroke="#000" stroke-width="7" stroke-linejoin="round"/>' +
    '<polygon points="614,270 540,252 540,332 614,350 588,310" fill="#FFF" stroke="#000" stroke-width="7" stroke-linejoin="round"/>' +
    '<path d="M96 250 Q208 232 320 250 T544 250 L544 330 Q432 348 320 330 T96 330 Z" fill="#FFF" stroke="#000" stroke-width="7" stroke-linejoin="round"/>' +
    '<polygon points="100,332 100,300 68,320" fill="#000"/><polygon points="540,332 540,300 572,320" fill="#000"/>' + nombre + '</g></svg>';
}

function imagenPropia(i, datos) {
  return '<img class="propio" alt="Logo: ' + esc(LOGOS[i][0] + " " + LOGOS[i][1].join(" ")) + '" src="data:image/png;base64,' + datos + '">';
}

/* ---------- Dibujo según el modo ---------- */
function ajustar() {
  enviar("streamlit:setFrameHeight", { height: Math.ceil(raiz.getBoundingClientRect().height) });
}
new ResizeObserver(ajustar).observe(raiz);

function dibujarCuadricula(a) {
  const hechos = new Set(a.completados || []);
  let html = '<div id="grid">';
  for (let i = 0; i < LOGOS.length; i++) {
    const hecho = hechos.has(i);
    const propio = a.propios && a.propios[i];
    html += '<div class="tarjeta' + (hecho ? " hecho" : "") + '" data-i="' + i + '" role="button" tabindex="0" style="animation-delay:' + (i * 0.07).toFixed(2) + 's" aria-label="' +
      esc((a.nombres && a.nombres[i]) || LOGOS[i][1].join(" ")) + (hecho ? " (completado)" : "") + '">' +
      '<div class="num">' + (i + 1) + '</div>' + (hecho ? '<div class="listo">✓ LISTO</div>' : "") +
      logoSVG(i, true, propio) +
      '<div class="jugar' + (hecho ? " repasar" : "") + '">' + (hecho ? "Repasar" : "Jugar") + ' →</div></div>';
  }
  raiz.innerHTML = html + '</div>';
  raiz.querySelectorAll(".tarjeta").forEach(function (t) {
    function elegir() { blip(); enviar("streamlit:setComponentValue", { value: { i: parseInt(t.getAttribute("data-i"), 10), t: Date.now() }, dataType: "json" }); }
    t.addEventListener("click", elegir);
    t.addEventListener("keydown", function (ev) { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); elegir(); } });
  });
}

function dibujarTitulo(a) {
  raiz.innerHTML = '<div id="uno" style="max-width:560px;margin:0">' + tituloSVG(a.i || 0, a.propios && a.propios[a.i || 0]) + '</div>';
}

function dibujarCarta(a) {
  const i = a.i || 0, hecho = (a.completados || []).indexOf(i) >= 0, propio = a.propios && a.propios[i];
  raiz.innerHTML = '<div class="tarjeta' + (hecho ? " hecho" : "") + '" style="cursor:default;animation:none">' +
    '<div class="num">' + (i + 1) + '</div>' + (hecho ? '<div class="listo">\u2713 LISTO</div>' : "") + (propio ? logoSolo(i, propio, 300) : logoSVG(i, true, propio)) + '</div>';
}

function dibujarUno(a) {
  const i = a.i || 0, propio = a.propios && a.propios[i];
  raiz.innerHTML = '<div id="uno">' + (propio ? logoSolo(i, propio, a.ancho || 380) : logoSVG(i, false, propio)) + '</div>';
}

window.addEventListener("message", function (e) {
  if (!e.data || e.data.type !== "streamlit:render") return;
  args = e.data.args || {};
  sonido = !!args.sonido;
  const f = JSON.stringify([args.modo, args.i, args.completados, args.nombres, (args.propios || []).map(function (p) { return p ? p.length : 0; }), args.modo]);
  if (f !== firma) {
    firma = f;
    if (args.modo === "logo") dibujarUno(args); else if (args.modo === "titulo") dibujarTitulo(args); else if (args.modo === "carta") dibujarCarta(args); else dibujarCuadricula(args);
  }
  ajustar();
});

enviar("streamlit:componentReady", { apiVersion: 1 });
try { dibujarCuadricula({ completados: [] }); ajustar(); } catch (e) {}
</script>
</body>
</html>
"""


@st.cache_resource
def preparar_componentes():
    """Escribe los componentes en una carpeta temporal y copia tus imágenes. Devuelve la carpeta."""
    paquetes = {"juego": HTML_JUEGO, "progreso": HTML_PROGRESO, "derechos": HTML_DERECHOS}
    huella = hashlib.md5("".join(paquetes.values()).encode("utf-8")).hexdigest()[:10]
    raiz = os.path.join(tempfile.gettempdir(), f"bajo_la_piel_{huella}")
    for nombre, contenido in paquetes.items():
        carpeta = os.path.join(raiz, nombre)
        os.makedirs(carpeta, exist_ok=True)
        with open(os.path.join(carpeta, "index.html"), "w", encoding="utf-8") as f:
            f.write(contenido)
    if os.path.isdir(CARPETA_IMG):
        shutil.copytree(CARPETA_IMG, os.path.join(raiz, "juego", "imagenes"), dirs_exist_ok=True)
    return raiz


_RAIZ = preparar_componentes()
escena_componente = components.declare_component("escena_interactiva", path=os.path.join(_RAIZ, "juego"))
progreso_componente = components.declare_component("progreso_stencil", path=os.path.join(_RAIZ, "progreso"))
derechos_componente = components.declare_component("derechos_logos", path=os.path.join(_RAIZ, "derechos"))


# --------------------------------------------------
# 7. Navegación principal
# --------------------------------------------------
PANTALLAS = {
    "home": pantalla_home,
    "selector": pantalla_selector,
    "escena": pantalla_escena,
    "conoce": pantalla_conoce,
    "final": pantalla_final,
}
try:
    PANTALLAS[st.session_state.pantalla]()
except Exception as _error:  # si algo falla, se muestra aquí en grande para poder copiarlo
    import traceback
    st.error("Ups, algo falló en esta pantalla. Mándame una captura de este cuadro.")
    st.code(traceback.format_exc(), language="text")
    if st.button("Volver al inicio", key="btn_error_inicio"):
        st.session_state.pantalla = "home"
        st.rerun()
