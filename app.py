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
                   ayuda=False, neon="", luces=None):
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
        luces=luces or [],
        key=clave,
        default=None,
    )


@st.cache_data(show_spinner=False)
def logo_base64(i):
    """Tu logo_N.png listo para mostrar: sobre fondo blanco y (si LOGOS_BN) en blanco y negro. None si no hay logo."""
    ruta = ruta_imagen(f"logo_{i + 1}")
    if not ruta:
        return None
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
    mostrar_escena(
        clave="exterior", modo="exterior", nombre="exterior_shop",
        alt="Ilustración en blanco y negro de la fachada de un tattoo shop de noche, con el letrero «Bajo la piel» y la puerta abierta.",
        neon="BAJO LA PIEL", luces=LUCES_EXTERIOR,
    )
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
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Empezar", type="primary", key="btn_empezar"):
            ir_a("selector")
    with col2:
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
    st.write("Toca un logo o su botón **JUGAR** para entrar a la escena. Completa los 7 para terminar el juego.")
    eleccion = derechos_componente(
        modo="cuadricula", i=0, propios=logos_propios(), completados=sorted(st.session_state.completados),
        nombres=[d["nombre"] for d in DERECHOS], sonido=st.session_state.sonido_pref,
        key="selector_derechos", default=None,
    )
    if eleccion and st.session_state.get("ultimo_selector") != eleccion["t"]:
        st.session_state.ultimo_selector = eleccion["t"]
        st.session_state.actual = int(eleccion["i"])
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
    st.markdown(f"## {i + 1}. {d['nombre']}")
    bloque(f'<div class="situacion">{d["escena"]}</div>')

    reveladas = st.session_state.pistas.setdefault(i, [])
    st.markdown("### Toca los objetos para descubrir las 3 pistas")
    ayuda = st.checkbox("Mostrar ayuda (marca los objetos pendientes)", key=f"ayuda_{i}")

    toque = mostrar_escena(
        clave=f"escena_{i}", modo="escena", nombre=f"escena_{i + 1}", alt=d["alt"],
        hotspots=HOTSPOTS[i], encontrados=reveladas, ayuda=ayuda, luces=LUCES_ESCENA,
    )
    # El componente avisa cuando se toca un objeto: se guarda la pista y se redibuja con su ✓
    if toque and st.session_state.get(f"ultimo_toque_{i}") != toque["t"]:
        st.session_state[f"ultimo_toque_{i}"] = toque["t"]
        if toque["k"] not in reveladas:
            reveladas.append(toque["k"])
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
  #coord { position: absolute; left: 10px; top: 10px; display: none; background: #000; color: #FFF; font-size: 15px;
           font-weight: 700; padding: 4px 10px; border-radius: 8px; pointer-events: none; }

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
    #mundo, .luz, .neonparp, .estrella, .farol, .gato, .prop, .zona.ayuda, .zona.nuevo { animation: none !important; }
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
</div>

<script>
/* ---------- Comunicación con Streamlit (sin librerías ni compilación) ---------- */
function enviar(tipo, datos) {
  window.parent.postMessage(Object.assign({ isStreamlitMessage: true, type: tipo }, datos), "*");
}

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

function arteExterior(neon) {
  const r = azar(7);
  let estrellas = "";
  for (let n = 0; n < 16; n++) estrellas += estrella4(Math.round(40 + r() * 1520), Math.round(30 + r() * 170), 8 + Math.round(r() * 8));
  let ciudad = "";
  for (let n = 0; n < 11; n++) {
    const x = n * 150 - 20, h = 140 + Math.round(r() * 160);
    ciudad += '<rect x="' + x + '" y="' + (800 - h) + '" width="140" height="' + h + '" fill="url(#puntos)" stroke="#000" stroke-width="5"/>';
  }
  return DEFS +
  '<rect width="1600" height="900" fill="#F4F1EA"/>' + estrellas +
  '<circle cx="1380" cy="130" r="64" fill="#FFF" stroke="#000" stroke-width="7"/><circle cx="1408" cy="114" r="56" fill="#F4F1EA"/>' +
  ciudad +
  /* edificio del local */
  '<rect x="300" y="230" width="1000" height="570" fill="url(#ladrillo)" stroke="#000" stroke-width="9"/>' +
  '<rect x="276" y="196" width="1048" height="44" fill="#000"/>' +
  /* letrero */
  '<rect x="440" y="266" width="720" height="180" rx="22" fill="#000" stroke="#000" stroke-width="6"/>' +
  '<rect x="458" y="284" width="684" height="144" rx="12" fill="none" stroke="#FFF" stroke-width="3" stroke-dasharray="14 10"/>' +
  '<text class="neonparp" x="800" y="394" text-anchor="middle" font-family="\'Pirata One\',\'UnifrakturCook\',Georgia,serif" font-size="118" fill="#FFF" textLength="600" lengthAdjust="spacingAndGlyphs">' + (neon || "BAJO LA PIEL") + '</text>' +
  /* vitrinas con flash */
  '<rect x="350" y="486" width="350" height="240" rx="10" fill="url(#rayas)" stroke="#000" stroke-width="9"/><rect x="366" y="502" width="318" height="208" fill="#FFF" stroke="#000" stroke-width="4"/>' +
  iconoEn("corazon", 380, 540, 120) + iconoEn("ancla", 540, 540, 120) + iconoEn("estrella", 460, 506, 70) +
  '<rect x="900" y="486" width="350" height="240" rx="10" fill="url(#rayas)" stroke="#000" stroke-width="9"/><rect x="916" y="502" width="318" height="208" fill="#FFF" stroke="#000" stroke-width="4"/>' +
  iconoEn("daga", 930, 540, 120) + iconoEn("rosa", 1090, 540, 120) + iconoEn("calavera", 1010, 506, 70) +
  /* puerta */
  '<rect x="740" y="480" width="160" height="322" rx="8" fill="#000"/><rect x="760" y="504" width="120" height="170" fill="#FFF"/><path d="M760 540 H880 M760 604 H880" stroke="#000" stroke-width="4"/>' +
  '<circle cx="866" cy="716" r="9" fill="#FFF"/>' +
  '<g class="neonparp"><rect x="766" y="448" width="108" height="34" rx="8" fill="#FFF" stroke="#000" stroke-width="5"/><text x="820" y="473" font-size="21" font-weight="900" text-anchor="middle" fill="#000" font-family="Arial">ABIERTO</text></g>' +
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

function arteInterior() {
  const marcos = ["corazon", "ancla", "daga", "rosa", "estrella", "calavera"];
  let paredes = "";
  marcos.forEach(function (n, k) {
    const x = 80 + k * 128, y = 100 + (k % 2) * 16;
    paredes += '<rect x="' + x + '" y="' + y + '" width="108" height="132" rx="6" fill="#FFF" stroke="#000" stroke-width="7"/>' + iconoEn(n, x + 10, y + 18, 88);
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
    const firma = a.modo + "|" + (a.neon || "");
    if (firma !== firmaArte) {
      firmaArte = firma;
      arte.innerHTML = a.modo === "exterior" ? arteExterior(a.neon) : arteInterior();
    }
  }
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
  #raiz { padding: 14px 14px 26px 14px; }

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
  .tarjeta.hecho { background: #EDEDED; }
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
function logoSVG(i, compacto) {
  const pref = LOGOS[i][0], lineas = LOGOS[i][1], dos = lineas.length > 1;
  const alto = compacto ? 352 : 404;
  const mitad = Math.min(250, pref.length * 8.6 + 18);
  const lin = (320 - mitad - 96) > 20
    ? '<line x1="96" y1="50" x2="' + (320 - mitad) + '" y2="50" stroke="#000" stroke-width="3"/><line x1="' + (320 + mitad) + '" y1="50" x2="544" y2="50" stroke="#000" stroke-width="3"/>' : "";
  let nombre = "";
  lineas.forEach(function (l, n) {
    const tam = dos ? 42 : 80;
    const y = dos ? (n === 0 ? 291 : 327) : 320;
    const ancho = Math.min(420, l.length * tam * 0.5);
    nombre += '<text x="323" y="' + (y + 3) + '" text-anchor="middle" font-family="\'Pirata One\',\'UnifrakturCook\',Georgia,serif" font-size="' + tam + '" fill="#9A9A9A" textLength="' + ancho + '" lengthAdjust="spacingAndGlyphs">' + esc(l) + '</text>' +
              '<text x="320" y="' + y + '" text-anchor="middle" font-family="\'Pirata One\',\'UnifrakturCook\',Georgia,serif" font-size="' + tam + '" fill="#000" textLength="' + ancho + '" lengthAdjust="spacingAndGlyphs">' + esc(l) + '</text>';
  });
  const barra = compacto ? "" :
    '<rect x="70" y="356" width="500" height="34" rx="8" fill="#000"/>' +
    '<text x="320" y="381" text-anchor="middle" font-family="\'Oswald\',Arial,sans-serif" font-weight="700" font-size="19" fill="#FFF" textLength="460" lengthAdjust="spacing">DERECHOS · SON TUYOS · DEFIÉNDELOS</text>';
  return '<svg viewBox="0 0 640 ' + alto + '" role="img" aria-label="Logo: ' + esc(pref + " " + lineas.join(" ")) + '">' +
    '<rect x="4" y="4" width="632" height="' + (alto - 8) + '" rx="28" fill="#FFF" stroke="#000" stroke-width="8"/>' +
    '<rect x="18" y="18" width="604" height="' + (alto - 36) + '" rx="18" fill="none" stroke="#000" stroke-width="2.5"/>' +
    estrella4(46, 50, 15, 'class="chispa"') + estrella4(594, 50, 15, 'class="chispa" style="animation-delay:1.2s"') +
    '<text x="320" y="58" text-anchor="middle" font-family="\'Oswald\',Arial,sans-serif" font-weight="700" font-size="25" fill="#000" textLength="' + Math.min(500, pref.length * 17) + '" lengthAdjust="spacing">' + esc(pref) + '</text>' +
    lin + rombo(320, 52, 0) +
    '<g transform="translate(220 70)">' + EMBLEMAS[i] + '</g>' +
    estrella4(112, 150, 14, 'class="chispa" style="animation-delay:.6s"') + estrella4(528, 150, 14, 'class="chispa" style="animation-delay:1.8s"') +
    rombo(86, 190, 7) + rombo(554, 190, 7) +
    /* cinta (parte de atrás, luego el cuerpo y las puntas dobladas) */
    '<polygon points="26,270 100,252 100,332 26,350 52,310" fill="#FFF" stroke="#000" stroke-width="7" stroke-linejoin="round"/>' +
    '<polygon points="614,270 540,252 540,332 614,350 588,310" fill="#FFF" stroke="#000" stroke-width="7" stroke-linejoin="round"/>' +
    '<path d="M96 250 Q208 232 320 250 T544 250 L544 330 Q432 348 320 330 T96 330 Z" fill="#FFF" stroke="#000" stroke-width="7" stroke-linejoin="round"/>' +
    '<polygon points="100,332 100,300 68,320" fill="#000"/><polygon points="540,332 540,300 572,320" fill="#000"/>' +
    nombre + barra + '</svg>';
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
      (propio ? imagenPropia(i, propio) : logoSVG(i, true)) +
      '<div class="jugar' + (hecho ? " repasar" : "") + '">' + (hecho ? "Repasar" : "Jugar") + ' →</div></div>';
  }
  raiz.innerHTML = html + '</div>';
  raiz.querySelectorAll(".tarjeta").forEach(function (t) {
    function elegir() { blip(); enviar("streamlit:setComponentValue", { value: { i: parseInt(t.getAttribute("data-i"), 10), t: Date.now() }, dataType: "json" }); }
    t.addEventListener("click", elegir);
    t.addEventListener("keydown", function (ev) { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); elegir(); } });
  });
}

function dibujarUno(a) {
  const i = a.i || 0, propio = a.propios && a.propios[i];
  raiz.innerHTML = '<div id="uno">' + (propio ? '<div class="marco">' + imagenPropia(i, propio) + '</div>' : logoSVG(i, false)) + '</div>';
}

window.addEventListener("message", function (e) {
  if (!e.data || e.data.type !== "streamlit:render") return;
  args = e.data.args || {};
  sonido = !!args.sonido;
  const f = JSON.stringify([args.modo, args.i, args.completados, args.nombres, (args.propios || []).map(function (p) { return p ? p.length : 0; })]);
  if (f !== firma) {
    firma = f;
    if (args.modo === "logo") dibujarUno(args); else dibujarCuadricula(args);
  }
  ajustar();
});

enviar("streamlit:componentReady", { apiVersion: 1 });
dibujarCuadricula({ completados: [] });
ajustar();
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
PANTALLAS[st.session_state.pantalla]()
