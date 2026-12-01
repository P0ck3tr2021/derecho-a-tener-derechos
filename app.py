# ==================================================
# BAJO LA PIEL
# Juego educativo sobre derechos para tatuadores
# Basado en la serie "Derechos. Son tuyos. Defiéndelos."
# de Espacios Abiertos y el Centro de Periodismo Investigativo
# ==================================================
# ==================================================
# BAJO LA PIEL
# Juego educativo sobre derechos para tatuadores
# Basado en la serie "Derechos. Son tuyos. Defiéndelos."
# de Espacios Abiertos y el Centro de Periodismo Investigativo
#
# TODO EL JUEGO VIVE EN ESTE ÚNICO ARCHIVO (app.py).
# Opcional: una carpeta "imagenes" al lado de app.py para tus ilustraciones.
# ==================================================
import hashlib
import os
import shutil
import tempfile

import streamlit as st
import streamlit.components.v1 as components
from PIL import Image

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

# Tus ilustraciones (opcional) van en la carpeta "imagenes", junto a app.py:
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
# Formato: (nombre del objeto, x %, y %, radio %, emoji provisional)
#   x, y  = centro del objeto, en porcentaje del ancho y alto de la imagen
#   radio = tamaño de la zona, en porcentaje del ancho de la imagen
#   emoji = dibujo provisional que se ve mientras no subas tu ilustración
# El orden coincide con las 3 pistas: 1) qué pasa, 2) quién se afecta, 3) qué derecho.
# Ajusta x, y con MODO_CALIBRACION = True cuando ya tengas tus ilustraciones.
# --------------------------------------------------
HOTSPOTS = {
    0: [("La puerta", 82, 55, 9, "🚪"), ("La mochila del cliente", 28, 72, 8, "🎒"), ("El cartel de la pared", 52, 22, 8, "📋")],
    1: [("El folleto del curso", 25, 60, 8, "📄"), ("La tatuadora", 50, 50, 9, "🧑‍🎨"), ("La nota sin intérprete", 78, 30, 8, "📝")],
    2: [("El tablón de cartas", 22, 35, 9, "✉️"), ("Los tatuadores frente a la laptop", 52, 60, 9, "💻"), ("El sello de la agencia", 80, 30, 8, "🏛️")],
    3: [("El afiche de la vista pública", 22, 35, 9, "📢"), ("Los dos tatuadores", 55, 62, 9, "💬"), ("El micrófono vacío", 82, 55, 8, "🎤")],
    4: [("Los mensajes sin responder", 25, 58, 8, "📱"), ("La tatuadora", 52, 50, 9, "🧑‍🎨"), ("La puerta de la oficina", 82, 40, 9, "🚪")],
    5: [("El reloj", 22, 25, 8, "🕛"), ("El cuarto sin ventilación", 78, 50, 10, "😷"), ("El tatuador agotado", 48, 62, 9, "😩")],
    6: [("El cliente que se burla", 25, 55, 9, "😏"), ("La tatuadora", 52, 55, 9, "🧑‍🎨"), ("El dueño", 80, 50, 9, "🤷")],
}

# Luces animadas que se superponen a TUS ilustraciones (si usas las provisionales, ya traen las suyas).
# tipo: "neon" parpadea, "lampara" late suave. x, y, r en % de la imagen.
LUCES_EXTERIOR = [
    {"tipo": "neon", "x": 50, "y": 22, "r": 22, "color": "#FF3B6B"},
    {"tipo": "lampara", "x": 12, "y": 48, "r": 16, "color": "#FFD27A"},
]
LUCES_ESCENA = [
    {"tipo": "lampara", "x": 50, "y": 10, "r": 30, "color": "#FFD27A"},
]

# Logos con lettering de tatuaje: (línea pequeña de arriba, [nombre grande en 1 o 2 líneas])
LOGOS = [
    ("EL DERECHO A TENER", ["DERECHOS"]),
    ("DERECHO A LA", ["EDUCACIÓN"]),
    ("DERECHO AL ACCESO A LA", ["INFORMACIÓN"]),
    ("DERECHO A LA", ["PARTICIPACIÓN", "POLÍTICA"]),
    ("DERECHO AL ACCESO A LA", ["JUSTICIA"]),
    ("DERECHO AL", ["TRABAJO"]),
    ("DERECHO A LA", ["DIGNIDAD"]),
]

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
# 4. Estilos visuales
# --------------------------------------------------
if st.get_option("theme.base") == "dark":
    st.markdown(
        """
<style>
.stApp { background: radial-gradient(ellipse at 50% -10%, #2A1A1F 0%, #14110F 55%, #0B0908 100%); }
</style>
""",
        unsafe_allow_html=True,
    )

st.markdown(
    """
<style>
.block-container { max-width: 1100px; padding-top: 1.5rem; padding-bottom: 4rem; }
.hero {
  padding: 2rem; border-radius: 22px; margin: 1rem 0 1.2rem 0; border: 2px solid #FFFFFF;
  background: linear-gradient(135deg, #14110F 0%, #3A2A24 100%); color: #FFFFFF;
}
.hero h1 { color: #FFFFFF; margin: 0; font-size: 3.2rem; line-height: 1.05; font-weight: 800; letter-spacing: .02em; }
.hero p { color: #FFFFFF; font-size: 1.15rem; line-height: 1.55; margin: 0.8rem 0 0 0; max-width: 760px; }
.hero .sello { color: #FFFFFF; font-size: 0.95rem; font-weight: 700; letter-spacing: .08em; opacity: .85; }
.card-derecho {
  border-radius: 18px; padding: 1.2rem; margin-bottom: 0.4rem;
  border: 3px solid #FFFFFF; min-height: 150px; box-shadow: 0 6px 16px rgba(0, 0, 0, .3);
}
.card-derecho.hecho { box-shadow: 0 0 0 3px #2E9E5B, 0 6px 16px rgba(0, 0, 0, .3); }
.card-icono { font-size: 2.2rem; }
.card-titulo { font-size: 1.2rem; font-weight: 750; margin: 0.3rem 0; }
.card-estado { font-size: 1rem; font-weight: 650; color: #2B2320; }
.situacion {
  background: #F7F8FA; border-left: 6px solid #304D6D; border-radius: 10px;
  padding: 1.1rem 1.3rem; font-size: 1.1rem; line-height: 1.55; margin: 0.8rem 0 1rem 0; color: #1B1B1B;
}
.pista {
  background: #FFF8E1; border-left: 6px solid #E0A800; border-radius: 10px;
  padding: .8rem 1.1rem; font-size: 1.05rem; line-height: 1.5; margin: .5rem 0; color: #1B1B1B;
  animation: aparece .45s ease-out both;
}
.explicacion {
  background: #EDF8F0; border-left: 6px solid #27653A; border-radius: 10px;
  padding: 1.1rem 1.3rem; font-size: 1.1rem; line-height: 1.55; margin: 1rem 0; color: #1B1B1B;
}
.resumen { font-size: 1.1rem; line-height: 1.6; color: #1B1B1B; }
.pie { text-align: center; opacity: .75; font-size: 0.9rem; margin-top: 3rem; }
div[data-testid="stButton"] button, a[data-testid^="stBaseLinkButton"] {
  width: 100%; border-radius: 999px; min-height: 3rem; font-weight: 650;
}
@keyframes aparece { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
.card-derecho, .situacion, .explicacion, .hero { animation: aparece .5s ease-out both; }
@media (prefers-reduced-motion: reduce) { .card-derecho, .situacion, .explicacion, .hero, .pista { animation: none; } }
@media (max-width: 700px) {
  .hero h1 { font-size: 2.1rem; }
  .hero { padding: 1.3rem; }
}
</style>
""",
    unsafe_allow_html=True,
)


# --------------------------------------------------
# 5. Funciones de ayuda
# --------------------------------------------------
def bloque(html):
    """Muestra HTML sin sangrías ni líneas vacías (evita que Markdown lo rompa)."""
    limpio = "\n".join(l.strip() for l in html.splitlines() if l.strip())
    st.markdown(limpio, unsafe_allow_html=True)


def ruta_imagen(archivo):
    """Ruta de una ilustración si existe en la carpeta imagenes/; si no, None."""
    ruta = os.path.join(CARPETA_IMG, archivo)
    return ruta if os.path.exists(ruta) else None


def proporcion_de(ruta):
    """Ancho/alto de la imagen (16/9 si todavía no hay imagen)."""
    if not ruta:
        return 16 / 9
    with Image.open(ruta) as im:
        return im.width / im.height


def mostrar_escena(*, clave, modo, alt, archivo, hotspots=None, encontrados=None,
                   ayuda=False, acento="#7A1F2B", neon="", luces=None):
    """Dibuja la escena animada (fachada o interior). Devuelve el objeto tocado, si lo hubo."""
    ruta = ruta_imagen(archivo)
    return escena_componente(
        modo=modo,
        alt=alt,
        imagen=f"imagenes/{archivo}" if ruta else None,
        proporcion=proporcion_de(ruta),
        hotspots=[
            {"k": k, "nombre": h[0], "x": h[1], "y": h[2], "r": h[3], "emoji": h[4]}
            for k, h in enumerate(hotspots or [])
        ],
        encontrados=list(encontrados or []),
        ayuda=ayuda,
        sonido=st.session_state.sonido_pref,
        calibracion=MODO_CALIBRACION and modo != "exterior",
        acento=acento,
        neon=neon,
        luces=luces or [],
        key=clave,
        default=None,
    )


def mostrar_logo(i):
    """Logo del derecho: tu archivo logo_N.png (sobre tarjeta blanca) o, si no hay, lettering de tatuaje."""
    ruta = ruta_imagen(f"logo_{i + 1}.png")
    if ruta:
        # El logo se pasa a blanco y negro y se coloca sobre una tarjeta blanca: así nunca desaparece sobre fondo oscuro.
        from PIL import ImageOps
        logo = Image.open(ruta).convert("RGBA")
        sobre_blanco = Image.new("RGBA", logo.size, (255, 255, 255, 255))
        sobre_blanco.alpha_composite(logo)
        gris = ImageOps.autocontrast(sobre_blanco.convert("L"))
        if gris.getextrema()[0] > 235:  # logo blanco sobre transparente: se invierte
            sobre_negro = Image.new("RGBA", logo.size, (0, 0, 0, 255))
            sobre_negro.alpha_composite(logo)
            gris = ImageOps.invert(ImageOps.autocontrast(sobre_negro.convert("L")))
        margen = max(24, gris.width // 12)
        tarjeta = Image.new("RGB", (gris.width + 2 * margen, gris.height + 2 * margen), "white")
        tarjeta.paste(gris, (margen, margen))
        st.image(tarjeta, width=360, caption=f"Logo: {DERECHOS[i]['nombre']}")
    else:
        prefijo, lineas = LOGOS[i]
        logo_componente(
            prefijo=prefijo, lineas=lineas,
            descripcion=f"Logo en lettering de tatuaje: {DERECHOS[i]['nombre']}",
            key=f"logo_{i}", default=None,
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
        if st.button("🏠 Inicio", key="btn_inicio"):
            ir_a("home")
        st.session_state.sonido_pref = st.toggle(
            "🔊 Sonido", value=st.session_state.sonido_pref, key="w_sonido")
    with col_progreso:
        barra_progreso()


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
        clave="exterior", modo="exterior", archivo="exterior_shop.png",
        alt="Ilustración de la fachada de un tattoo shop de noche, con el letrero de neón «Bajo la piel» y la puerta abierta.",
        neon="BAJO LA PIEL", luces=LUCES_EXTERIOR,
    )
    bloque(
        """
        <div class="hero">
        <div class="sello">JUEGO EDUCATIVO</div>
        <h1>Bajo la piel</h1>
        <p>Entra al estudio, mira lo que pasa y descubre qué derechos están en juego
        en el día a día de quienes tatúan.</p>
        </div>
        """
    )
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🖋️ Empezar", type="primary", key="btn_empezar"):
            ir_a("selector")
    with col2:
        st.link_button("📖 Sobre el proyecto", URL_PROYECTO)
    st.session_state.sonido_pref = st.toggle(
        "🔊 Sonido", value=st.session_state.sonido_pref, key="w_sonido_home")
    if URL_APP:
        st.caption("Comparte el juego copiando este enlace:")
        st.code(URL_APP, language=None)
    pie_de_pagina()


def pantalla_selector():
    barra_superior()
    st.markdown("## ¿Cuánto conoces tus derechos?")
    st.write("Escoge un derecho para entrar a la escena. Completa los 7 para terminar el juego.")
    columnas = st.columns(3, gap="medium")
    for i, d in enumerate(DERECHOS):
        with columnas[i % 3]:
            hecho = i in st.session_state.completados
            estado = "✓ Completado" if hecho else "Pendiente"
            bloque(
                f"""
                <div class="card-derecho{' hecho' if hecho else ''}" style="background:{d['fondo']}; border-top:6px solid {d['acento']};">
                <div class="card-icono">{d['icono']}</div>
                <div class="card-titulo" style="color:{d['acento']};">{i + 1}. {d['nombre']}</div>
                <div class="card-estado">{estado}</div>
                </div>
                """
            )
            etiqueta = "Repasar" if hecho else "Jugar"
            if st.button(etiqueta, key=f"sel_{i}"):
                st.session_state.actual = i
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


def pantalla_escena():
    i = st.session_state.actual
    d = DERECHOS[i]
    barra_superior()
    st.markdown(f"## {d['icono']} {d['nombre']}")
    bloque(f'<div class="situacion">{d["escena"]}</div>')

    reveladas = st.session_state.pistas.setdefault(i, [])
    st.markdown("### Toca los objetos de la escena para descubrir las 3 pistas")
    ayuda = st.checkbox("💡 Mostrar ayuda (marca los objetos pendientes)", key=f"ayuda_{i}")

    toque = mostrar_escena(
        clave=f"escena_{i}", modo="escena", archivo=f"escena_{i + 1}.png", alt=d["alt"],
        hotspots=HOTSPOTS[i], encontrados=reveladas, ayuda=ayuda,
        acento=d["acento"], luces=LUCES_ESCENA,
    )
    # El componente avisa cuando se toca un objeto: se guarda la pista y se redibuja con su ✓
    if toque and st.session_state.get(f"ultimo_toque_{i}") != toque["t"]:
        st.session_state[f"ultimo_toque_{i}"] = toque["t"]
        if toque["k"] not in reveladas:
            reveladas.append(toque["k"])
        st.rerun()

    st.markdown(f"**Pistas encontradas: {len(reveladas)} de 3**")
    for k in sorted(reveladas):
        icono, titulo, texto = d["pistas"][k]
        nombre = HOTSPOTS[i][k][0]
        bloque(f'<div class="pista"><b>{icono} {titulo}</b> · <i>{nombre}</i><br>{texto}</div>')

    decision = st.session_state.decisiones.get(i)
    if decision is None:
        todas = len(reveladas) == 3
        if not todas:
            st.caption("Encuentra las 3 pistas para poder continuar.")
        if st.button("Continuar →", type="primary", disabled=not todas, key=f"cont_{i}"):
            dialogo_decision(i)
    else:
        texto_op, _, retro = d["opciones"][decision]
        st.markdown("### Tu decisión")
        st.write(f"**{texto_op}**")
        st.write(retro)
        bloque(f'<div class="explicacion">{d["explicacion"]}</div>')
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
        <div class="card-derecho" style="background:{d['fondo']}; border-top:6px solid {d['acento']};">
        <div class="card-titulo" style="color:{d['acento']};">{d['nombre']}</div>
        <div class="resumen">{d['resumen']}</div>
        </div>
        """
    )
    st.markdown("### Video")
    st.video(f"https://www.youtube.com/watch?v={d['video']}")
    st.markdown("### Material para profundizar")
    col1, col2 = st.columns(2)
    with col1:
        st.link_button("📄 Material educativo (PDF)", d["pdf"])
    with col2:
        st.link_button("🖨️ Formato libro B/N (PDF)", d["pdf_bn"])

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
        """
        <div class="hero">
        <div class="sello">¡MISIÓN CUMPLIDA!</div>
        <h1>Felicitaciones</h1>
        <p>Ahora eres un tatuador o tatuadora que comprende sus derechos. Ya sabes
        reconocerlos en el estudio, hablar de ellos y defenderlos junto a tu comunidad.</p>
        </div>
        """
    )
    col1, col2 = st.columns(2)
    with col1:
        st.link_button("📖 Conoce más sobre la serie", URL_PROYECTO)
    with col2:
        if st.button("🔄 Jugar de nuevo", key="btn_reiniciar"):
            for clave, valor in ESTADO_INICIAL.items():
                if clave in ("sonido_pref", "pantalla"):
                    continue
                st.session_state[clave] = type(valor)() if isinstance(valor, (list, dict)) else valor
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

  /* Marco blanco: da contraste aunque la página sea oscura */
  #marco {
    position: relative; width: 100%; box-sizing: border-box; overflow: hidden; --u: 10px;
    border: 4px solid #FFFFFF; border-radius: 18px; background: #14110F;
    box-shadow: 0 6px 18px rgba(0, 0, 0, .35);
  }
  #mundo { position: absolute; inset: 0; transform-origin: 50% 55%; animation: respiro 18s ease-in-out infinite; }
  #img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: none; }
  #arte { position: absolute; inset: 0; width: 100%; height: 100%; display: none; }

  /* Props provisionales (emoji) cuando todavía no hay ilustración */
  .prop { position: absolute; transform: translate(-50%, -50%); line-height: 1; pointer-events: none;
          filter: drop-shadow(0 6px 6px rgba(0, 0, 0, .55)); animation: flota 3.4s ease-in-out infinite; }
  .prop::before { content: ""; position: absolute; left: 50%; top: 50%; width: 130%; aspect-ratio: 1 / 1; transform: translate(-50%, -50%);
                  border-radius: 50%; background: radial-gradient(circle, rgba(255, 255, 255, .22), transparent 70%); z-index: -1; }

  .luz { position: absolute; transform: translate(-50%, -50%); aspect-ratio: 1 / 1; border-radius: 50%;
         mix-blend-mode: screen; pointer-events: none; opacity: .75; }
  .luz.neon { animation: parpadeo 5s infinite; }
  .luz.lampara { animation: pulso 4s ease-in-out infinite; }

  #vineta { position: absolute; inset: 0; pointer-events: none;
            background: radial-gradient(ellipse at center, transparent 55%, rgba(0, 0, 0, .5) 100%); }
  #particulas { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }

  .zona { position: absolute; transform: translate(-50%, -50%); aspect-ratio: 1 / 1; border-radius: 50%;
          cursor: pointer; box-sizing: border-box; outline: none; transition: box-shadow .2s; }
  .zona:hover, .zona:focus-visible { box-shadow: 0 0 0 3px rgba(255, 214, 10, .95), 0 0 20px rgba(255, 214, 10, .6); }
  .zona.ayuda { border: 4px solid #FFD60A; background: rgba(255, 214, 10, .18); animation: latido 1.4s ease-in-out infinite; }
  .zona.hallado { border: 5px solid #2E9E5B; background: rgba(46, 158, 91, .32); }
  .zona.hallado::after { content: "\2713"; position: absolute; inset: 0; display: flex; align-items: center; justify-content: center;
                         color: #FFFFFF; font-weight: 900; font-size: clamp(18px, 4vw, 40px); text-shadow: 0 2px 4px rgba(0, 0, 0, .6); }
  .zona.nuevo { animation: pop .5s ease-out; }
  .etiqueta { position: absolute; top: 100%; left: 50%; transform: translateX(-50%); margin-top: 6px; display: none;
              background: #FFFFFF; color: #111; font-size: 14px; font-weight: 700; padding: 3px 9px; border-radius: 8px; white-space: nowrap; }
  .zona.hallado .etiqueta { display: block; }
  .modo-calibracion .zona { border: 3px dashed #FFD60A; }
  .modo-calibracion .zona .etiqueta { display: block; }

  #aviso { position: absolute; left: 50%; bottom: 14px; transform: translateX(-50%); background: #FFFFFF; color: #111;
           padding: 8px 16px; border-radius: 999px; font-weight: 700; font-size: 15px; opacity: 0; transition: opacity .25s;
           pointer-events: none; max-width: 90%; text-align: center; }
  #aviso.visible { opacity: 1; }
  #coord { position: absolute; left: 10px; top: 10px; display: none; background: #000; color: #FFF; font-size: 15px;
           font-weight: 700; padding: 4px 10px; border-radius: 8px; pointer-events: none; }

  .estrella { animation: titila 3s ease-in-out infinite; }
  .neonparp { animation: parpadeo 6s infinite; }
  .farol { animation: pulso 3.5s ease-in-out infinite; }
  .gato { animation: cola 2.6s ease-in-out infinite; transform-origin: 0 0; }

  @keyframes respiro { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.035); } }
  @keyframes parpadeo { 0%, 18%, 22%, 25%, 53%, 57%, 100% { opacity: 1; } 20%, 24%, 55% { opacity: .35; } }
  @keyframes pulso { 0%, 100% { opacity: .55; } 50% { opacity: 1; } }
  @keyframes titila { 0%, 100% { opacity: .9; } 50% { opacity: .25; } }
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

/* ---------- Arte provisional: fachada y escenas dibujadas con SVG ---------- */
function azar(semilla) { let s = semilla; return function () { s = (s * 16807) % 2147483647; return s / 2147483647; }; }

function arteExterior(neon) {
  const r = azar(7);
  let estrellas = "";
  for (let n = 0; n < 55; n++) {
    estrellas += '<circle class="estrella" cx="' + Math.round(r() * 1600) + '" cy="' + Math.round(r() * 380) + '" r="' + (1 + r() * 2.2).toFixed(1) +
      '" fill="#FFF3D6" style="animation-delay:' + (r() * 3).toFixed(2) + 's"/>';
  }
  let edificios = "";
  for (let n = 0; n < 11; n++) {
    const x = n * 150 - 20, h = 180 + Math.round(r() * 220);
    edificios += '<rect x="' + x + '" y="' + (700 - h) + '" width="140" height="' + h + '" fill="#171428"/>';
    for (let v = 0; v < 6; v++) if (r() > 0.55) {
      edificios += '<rect x="' + (x + 16 + (v % 3) * 38) + '" y="' + (700 - h + 20 + Math.floor(v / 3) * 46) + '" width="18" height="26" fill="#FFD27A" opacity=".7"/>';
    }
  }
  const letras = (neon || "BAJO LA PIEL");
  return '' +
  '<defs>' +
  '<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#090818"/><stop offset=".6" stop-color="#2A1238"/><stop offset="1" stop-color="#6A1D44"/></linearGradient>' +
  '<linearGradient id="vidrio" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE0A8"/><stop offset="1" stop-color="#B9652E"/></linearGradient>' +
  '<pattern id="ladrillo" width="64" height="32" patternUnits="userSpaceOnUse"><rect width="64" height="32" fill="#4A2620"/>' +
  '<path d="M0 31H64M0 15H64M32 0V16M0 16V32M64 16V32" stroke="#2A1410" stroke-width="3" fill="none"/></pattern>' +
  '<filter id="brillo" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>' +
  '<radialGradient id="halo"><stop offset="0" stop-color="#FFD27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFD27A" stop-opacity="0"/></radialGradient>' +
  '</defs>' +
  '<rect width="1600" height="900" fill="url(#cielo)"/>' + estrellas +
  '<circle cx="1360" cy="150" r="62" fill="#FFF3D6"/><circle cx="1388" cy="136" r="56" fill="#2A1238"/>' +
  edificios +
  '<rect x="330" y="250" width="940" height="560" fill="url(#ladrillo)"/>' +
  '<rect x="310" y="232" width="980" height="34" rx="6" fill="#1C0F0C"/>' +
  '<rect x="470" y="292" width="660" height="160" rx="18" fill="#14110F" stroke="#FFFFFF" stroke-width="6"/>' +
  '<rect x="486" y="308" width="628" height="128" rx="10" fill="none" stroke="#FF3B6B" stroke-width="3" opacity=".8"/>' +
  '<text class="neonparp" x="800" y="398" text-anchor="middle" font-family="\'Pirata One\',\'UnifrakturCook\',Georgia,serif" font-size="108" fill="#FFE3EC" stroke="#FF3B6B" stroke-width="2" filter="url(#brillo)" textLength="560" lengthAdjust="spacingAndGlyphs">' + letras + '</text>' +
  '<g><rect x="390" y="490" width="330" height="230" rx="10" fill="#0E0A09" stroke="#FFFFFF" stroke-width="5"/><rect x="402" y="502" width="306" height="206" fill="url(#vidrio)"/>' +
  '<text x="480" y="640" font-size="86" text-anchor="middle">❤️</text><text x="620" y="640" font-size="86" text-anchor="middle">⚓</text><text x="550" y="560" font-size="56" text-anchor="middle">⭐</text></g>' +
  '<g><rect x="880" y="490" width="330" height="230" rx="10" fill="#0E0A09" stroke="#FFFFFF" stroke-width="5"/><rect x="892" y="502" width="306" height="206" fill="url(#vidrio)"/>' +
  '<text x="970" y="640" font-size="86" text-anchor="middle">🗡️</text><text x="1110" y="640" font-size="86" text-anchor="middle">🌹</text><text x="1040" y="560" font-size="56" text-anchor="middle">💀</text></g>' +
  '<rect x="745" y="500" width="150" height="300" rx="8" fill="#2B1A14" stroke="#FFFFFF" stroke-width="5"/><rect x="765" y="525" width="110" height="150" fill="url(#vidrio)" opacity=".85"/>' +
  '<circle cx="870" cy="690" r="9" fill="#F5C26B"/><rect x="745" y="800" width="150" height="14" fill="#555"/>' +
  '<g class="neonparp"><rect x="770" y="456" width="100" height="32" rx="8" fill="#0E0A09" stroke="#3DFF8A" stroke-width="3" filter="url(#brillo)"/>' +
  '<text x="820" y="480" font-size="22" font-weight="900" text-anchor="middle" fill="#B6FFD2" font-family="Arial">ABIERTO</text></g>' +
  '<rect y="810" width="1600" height="90" fill="#17151F"/><rect y="806" width="1600" height="10" fill="#2D2A3A"/>' +
  '<ellipse cx="800" cy="850" rx="420" ry="26" fill="#FF3B6B" opacity=".14"/>' +
  '<g class="farol"><circle cx="190" cy="430" r="210" fill="url(#halo)"/></g>' +
  '<rect x="184" y="400" width="12" height="410" fill="#0E0A09"/><rect x="150" y="394" width="80" height="16" rx="8" fill="#0E0A09"/><circle cx="190" cy="384" r="16" fill="#FFE9B0"/>' +
  '<g transform="translate(1440 800)"><ellipse cx="0" cy="-16" rx="34" ry="20" fill="#0A0A0F"/><circle cx="30" cy="-34" r="16" fill="#0A0A0F"/>' +
  '<path d="M 22 -46 L 26 -62 L 34 -48 Z M 36 -48 L 42 -62 L 46 -44 Z" fill="#0A0A0F"/><circle cx="36" cy="-36" r="2.6" fill="#FFE9B0"/><circle cx="44" cy="-34" r="2.6" fill="#FFE9B0"/>' +
  '<g class="gato"><path d="M -30 -20 C -70 -30, -70 -70, -48 -80" fill="none" stroke="#0A0A0F" stroke-width="9" stroke-linecap="round"/></g></g>';
}

function arteInterior(acento) {
  const ac = acento || "#7A1F2B";
  let marcos = "", iconos = ["❤️", "⚓", "🗡️", "🌹", "🦋", "💀"];
  for (let n = 0; n < 6; n++) {
    const x = 90 + n * 118, y = 120 + (n % 2) * 14;
    marcos += '<rect x="' + x + '" y="' + y + '" width="96" height="120" rx="6" fill="#F5EFE8" stroke="#0E0A09" stroke-width="5"/>' +
              '<text x="' + (x + 48) + '" y="' + (y + 78) + '" font-size="52" text-anchor="middle">' + iconos[n] + '</text>';
  }
  return '' +
  '<defs>' +
  '<linearGradient id="pared" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1F1B"/><stop offset="1" stop-color="#3B2A24"/></linearGradient>' +
  '<pattern id="baldosa" width="100" height="100" patternUnits="userSpaceOnUse"><rect width="100" height="100" fill="#1B1614"/><rect width="50" height="50" fill="#2A2320"/><rect x="50" y="50" width="50" height="50" fill="#2A2320"/></pattern>' +
  '<radialGradient id="cono" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#FFE0A8" stop-opacity=".85"/><stop offset="1" stop-color="#FFE0A8" stop-opacity="0"/></radialGradient>' +
  '<linearGradient id="noche" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B0A1E"/><stop offset="1" stop-color="#4B1A3A"/></linearGradient>' +
  '</defs>' +
  '<rect width="1600" height="900" fill="url(#pared)"/>' +
  '<rect y="560" width="1600" height="26" fill="' + ac + '"/>' +
  '<rect y="586" width="1600" height="314" fill="url(#baldosa)"/>' +
  marcos +
  '<rect x="960" y="110" width="360" height="270" rx="10" fill="#0E0A09" stroke="#FFFFFF" stroke-width="6"/><rect x="974" y="124" width="332" height="242" fill="url(#noche)"/>' +
  '<line x1="1140" y1="124" x2="1140" y2="366" stroke="#0E0A09" stroke-width="6"/><line x1="974" y1="245" x2="1306" y2="245" stroke="#0E0A09" stroke-width="6"/>' +
  '<circle class="estrella" cx="1040" cy="180" r="3" fill="#FFF3D6"/><circle class="estrella" cx="1230" cy="210" r="2.6" fill="#FFF3D6" style="animation-delay:1s"/><circle class="estrella" cx="1190" cy="160" r="2.2" fill="#FFF3D6" style="animation-delay:2s"/>' +
  '<line x1="800" y1="0" x2="800" y2="96" stroke="#0E0A09" stroke-width="6"/><path d="M 730 150 Q 800 70 870 150 Z" fill="#0E0A09" stroke="#FFFFFF" stroke-width="3"/>' +
  '<g class="farol"><path d="M 740 150 L 480 640 L 1120 640 L 860 150 Z" fill="url(#cono)"/></g>' +
  '<g transform="translate(980 600)"><path d="M -140 60 L -110 -40 L 110 -40 L 190 -90 L 230 -60 L 150 40 L 130 60 Z" fill="#7A1F2B" stroke="#0E0A09" stroke-width="6"/>' +
  '<rect x="-20" y="60" width="40" height="110" fill="#2B2320" stroke="#0E0A09" stroke-width="5"/><rect x="-110" y="168" width="220" height="22" rx="10" fill="#0E0A09"/></g>' +
  '<g transform="translate(190 620)"><rect x="-120" y="0" width="300" height="24" rx="6" fill="#0E0A09" stroke="#FFFFFF" stroke-width="3"/><rect x="-100" y="24" width="14" height="150" fill="#0E0A09"/><rect x="150" y="24" width="14" height="150" fill="#0E0A09"/></g>' +
  '<ellipse cx="800" cy="835" rx="620" ry="34" fill="#000" opacity=".25"/>';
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
    p.textContent = h.emoji || "❓";
    p.style.left = h.x + "%"; p.style.top = h.y + "%";
    p.style.fontSize = "calc(var(--u) * " + (h.r * 1.7).toFixed(2) + ")";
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
    const firma = a.modo + "|" + (a.neon || "") + "|" + (a.acento || "");
    if (firma !== firmaArte) {
      firmaArte = firma;
      arte.innerHTML = a.modo === "exterior" ? arteExterior(a.neon) : arteInterior(a.acento);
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

/* ---------- Partículas flotantes (polvo / humo) ---------- */
let particulas = [];
function nuevaParticula(inicio) {
  return { x: Math.random() * lienzo.width, y: inicio ? Math.random() * lienzo.height : lienzo.height + 10,
           r: 1 + Math.random() * 2.6, vy: 0.15 + Math.random() * 0.45, vx: (Math.random() - 0.5) * 0.25,
           a: 0.15 + Math.random() * 0.35 };
}
function ajustarLienzo() {
  lienzo.width = marco.clientWidth; lienzo.height = marco.clientHeight;
  marco.style.setProperty("--u", (marco.clientWidth / 100) + "px");
  particulas = Array.from({ length: 30 }, function () { return nuevaParticula(true); });
}
function bucle() {
  pincel.clearRect(0, 0, lienzo.width, lienzo.height);
  particulas.forEach(function (p) {
    p.y -= p.vy; p.x += p.vx + Math.sin(p.y / 40) * 0.15;
    if (p.y < -10) Object.assign(p, nuevaParticula(false));
    pincel.beginPath();
    pincel.fillStyle = "rgba(255,226,170," + p.a + ")";
    pincel.arc(p.x, p.y, p.r, 0, 6.2832);
    pincel.fill();
  });
  requestAnimationFrame(bucle);
}

function ajustar() {
  enviar("streamlit:setFrameHeight", { height: Math.ceil(marco.getBoundingClientRect().height) + 8 });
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
  .txt { font-weight: 800; fill: #2B1B12; }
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
      <stop offset="0" stop-color="#8A4B1F"/><stop offset=".5" stop-color="#D98B49"/><stop offset="1" stop-color="#8A4B1F"/>
    </linearGradient>
    <linearGradient id="plata" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#8E959B"/><stop offset=".5" stop-color="#F1F3F4"/><stop offset="1" stop-color="#8E959B"/>
    </linearGradient>
    <filter id="sombra" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity=".35"/>
    </filter>
  </defs>

  <!-- Piel: fondo claro, así se ve sobre cualquier tema (claro u oscuro) -->
  <rect x="2" y="2" width="796" height="266" rx="22" fill="url(#piel)" stroke="#FFFFFF" stroke-width="4"/>
  <text id="titulo" class="txt" x="24" y="34" font-size="20">Progreso</text>
  <text id="etapa" class="txt" x="776" y="34" font-size="18" text-anchor="end" fill="#7A1F2B" style="fill:#7A1F2B">0%</text>

  <!-- 1) Stencil: el papel de transferencia (morado), ya impreso sobre la piel -->
  <path id="stencilAncho" fill="none" stroke="#7B5EA7" stroke-opacity=".28" stroke-width="16" stroke-linecap="round"/>
  <path id="stencil" fill="none" stroke="#6B46A8" stroke-width="3.5" stroke-dasharray="2 9" stroke-linecap="round"/>

  <!-- 2) Piel irritada y 3) Tinta: se dibujan detrás de la máquina -->
  <path id="rojo" fill="none" stroke="#C0504D" stroke-opacity=".38" stroke-width="15" stroke-linecap="round"/>
  <path id="tinta" fill="none" stroke="#111111" stroke-width="7" stroke-linecap="round"/>

  <g id="marcas"></g>
  <g id="chispas"></g>

  <!-- Máquina de tatuar: la punta de la aguja está en (0,0) -->
  <g id="maquina" filter="url(#sombra)">
    <g id="cuerpo" transform="scale(.78)">
      <g transform="rotate(-14)">
        <line x1="0" y1="0" x2="0" y2="-16" stroke="#555" stroke-width="2.4"/>
        <path d="M -5 -16 L 5 -16 L 8 -50 L -8 -50 Z" fill="url(#plata)" stroke="#222" stroke-width="2"/>
        <rect x="-10" y="-60" width="20" height="12" rx="3" fill="#2B2B2B" stroke="#111" stroke-width="2"/>
        <rect x="-20" y="-94" width="12" height="36" rx="3" fill="url(#cobre)" stroke="#222" stroke-width="2"/>
        <rect x="8" y="-94" width="12" height="36" rx="3" fill="url(#cobre)" stroke="#222" stroke-width="2"/>
        <rect x="-26" y="-100" width="52" height="9" rx="3" fill="#B3261E" stroke="#222" stroke-width="2"/>
        <rect x="-4" y="-120" width="8" height="22" fill="#2B2B2B"/>
        <circle cx="0" cy="-122" r="5" fill="#B3261E" stroke="#222" stroke-width="2"/>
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

HTML_LOGO = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Logo</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Pirata+One&family=Oswald:wght@600&display=swap" rel="stylesheet">
<style>
  html, body { margin: 0; padding: 0; background: transparent; overflow: hidden; }
  svg { display: block; width: 100%; max-width: 560px; height: auto; margin: 0 auto; }
  .entra { animation: entra .7s cubic-bezier(.2, .9, .3, 1.2) both; transform-origin: 50% 50%; }
  @keyframes entra { from { opacity: 0; transform: scale(.86) rotate(-2deg); } to { opacity: 1; transform: none; } }
  @media (prefers-reduced-motion: reduce) { .entra { animation: none; } }
</style>
</head>
<body>
<svg id="logo" viewBox="0 0 640 330" role="img" aria-label="Logo"></svg>

<script>
function enviar(tipo, datos) {
  window.parent.postMessage(Object.assign({ isStreamlitMessage: true, type: tipo }, datos), "*");
}
const svg = document.getElementById("logo");
const NOMBRE = "'Pirata One','UnifrakturCook',Georgia,'Times New Roman',serif";
const ROTULO = "'Oswald','Arial Narrow',Impact,Arial,sans-serif";

function escapar(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }

/* Rombo pequeño (adorno de flash tatuaje) */
function rombo(x, y, r) { return '<path d="M ' + x + ' ' + (y - r) + ' L ' + (x + r) + ' ' + y + ' L ' + x + ' ' + (y + r) + ' L ' + (x - r) + ' ' + y + ' Z" fill="#111"/>'; }

function dibujar(prefijo, lineas, descripcion) {
  const una = lineas.length === 1;
  const tam = una ? 112 : 74;
  const ys = una ? [206] : [170, 240];
  let nombres = "";
  lineas.forEach(function (l, n) {
    const ancho = Math.min(530, l.length * tam * 0.56);
    const t = escapar(l);
    /* sombra gris detrás + letras negras: efecto de flash de tatuaje */
    nombres += '<text x="324" y="' + (ys[n] + 4) + '" text-anchor="middle" font-family="' + NOMBRE + '" font-size="' + tam + '" fill="#9A9A9A" textLength="' + ancho + '" lengthAdjust="spacingAndGlyphs">' + t + '</text>';
    nombres += '<text x="320" y="' + ys[n] + '" text-anchor="middle" font-family="' + NOMBRE + '" font-size="' + tam + '" fill="#111" textLength="' + ancho + '" lengthAdjust="spacingAndGlyphs">' + t + '</text>';
  });
  const anchoPref = Math.min(500, prefijo.length * 20);
  svg.innerHTML =
    '<g class="entra">' +
    '<rect x="4" y="4" width="632" height="322" rx="30" fill="#FFFFFF" stroke="#111" stroke-width="8"/>' +
    '<rect x="18" y="18" width="604" height="294" rx="20" fill="none" stroke="#111" stroke-width="2.5"/>' +
    rombo(40, 40, 8) + rombo(600, 40, 8) +
    '<text x="320" y="74" text-anchor="middle" font-family="' + ROTULO + '" font-weight="600" font-size="27" fill="#111" textLength="' + anchoPref + '" lengthAdjust="spacing">' + escapar(prefijo) + '</text>' +
    '<line x1="90" y1="92" x2="290" y2="92" stroke="#111" stroke-width="3"/><line x1="350" y1="92" x2="550" y2="92" stroke="#111" stroke-width="3"/>' + rombo(320, 92, 9) +
    nombres +
    '<polygon points="70,262 570,262 592,283 570,304 70,304 48,283" fill="#111"/>' +
    '<polygon points="48,283 26,283 36,268 36,298" fill="#111"/><polygon points="592,283 614,283 604,268 604,298" fill="#111"/>' +
    '<text x="320" y="291" text-anchor="middle" font-family="' + ROTULO + '" font-weight="600" font-size="19" fill="#FFFFFF" textLength="470" lengthAdjust="spacing">DERECHOS · SON TUYOS · DEFIÉNDELOS</text>' +
    '</g>';
  svg.setAttribute("aria-label", descripcion || ("Logo: " + prefijo + " " + lineas.join(" ")));
}

function ajustar() {
  enviar("streamlit:setFrameHeight", { height: Math.ceil(svg.getBoundingClientRect().height) + 6 });
}
new ResizeObserver(ajustar).observe(svg);

let firma = "";
window.addEventListener("message", function (e) {
  if (!e.data || e.data.type !== "streamlit:render") return;
  const a = e.data.args || {};
  const f = JSON.stringify(a);
  if (f !== firma) { firma = f; dibujar(a.prefijo || "", a.lineas || [""], a.descripcion); }
  ajustar();
});

enviar("streamlit:componentReady", { apiVersion: 1 });
dibujar("DERECHO A LA", ["DIGNIDAD"]);
ajustar();
</script>
</body>
</html>
"""


@st.cache_resource
def preparar_componentes():
    """Escribe los componentes en una carpeta temporal y copia tus imágenes. Devuelve la carpeta."""
    paquetes = {"juego": HTML_JUEGO, "progreso": HTML_PROGRESO, "logo": HTML_LOGO}
    huella = hashlib.md5("".join(paquetes.values()).encode("utf-8")).hexdigest()[:10]
    raiz = os.path.join(tempfile.gettempdir(), f"bajo_la_piel_{huella}")
    for nombre, html in paquetes.items():
        carpeta = os.path.join(raiz, nombre)
        os.makedirs(carpeta, exist_ok=True)
        with open(os.path.join(carpeta, "index.html"), "w", encoding="utf-8") as f:
            f.write(html)
    if os.path.isdir(CARPETA_IMG):
        shutil.copytree(CARPETA_IMG, os.path.join(raiz, "juego", "imagenes"), dirs_exist_ok=True)
    return raiz


_RAIZ = preparar_componentes()
escena_componente = components.declare_component("escena_interactiva", path=os.path.join(_RAIZ, "juego"))
progreso_componente = components.declare_component("progreso_stencil", path=os.path.join(_RAIZ, "progreso"))
logo_componente = components.declare_component("logo_tatuaje", path=os.path.join(_RAIZ, "logo"))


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
