# ==================================================
# BAJO LA PIEL
# Juego educativo sobre derechos para tatuadores
# Basado en la serie "Derechos. Son tuyos. Defiéndelos."
# de Espacios Abiertos y el Centro de Periodismo Investigativo
# ==================================================
import os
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

# Carpetas del proyecto (todo vive junto en el repositorio)
BASE = os.path.dirname(os.path.abspath(__file__))
CARPETA_IMG = os.path.join(BASE, "componente_juego", "imagenes")  # aquí van tus ilustraciones

# Componentes animados (cada uno es una carpeta con un index.html)
escena_componente = components.declare_component(
    "escena_interactiva", path=os.path.join(BASE, "componente_juego"))
progreso_componente = components.declare_component(
    "progreso_stencil", path=os.path.join(BASE, "componente_progreso"))
logo_componente = components.declare_component(
    "logo_tatuaje", path=os.path.join(BASE, "componente_logo"))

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
    """Ruta de una ilustración si existe en componente_juego/imagenes/; si no, None."""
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
