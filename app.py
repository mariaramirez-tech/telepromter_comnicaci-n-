import html
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Teleprompter de Estudio", layout="wide")

st.title("Teleprompter para Ciencias de la Comunicación")
st.write("Pega tu guion, ajusta la velocidad y practica tu lectura frente a cámara.")

# --- CONTROLES EN BARRA LATERAL ---
st.sidebar.header("Configuración de lectura")
velocidad = st.sidebar.slider("Velocidad de desplazamiento", 1, 10, 3)
tamano_fuente = st.sidebar.slider("Tamaño de letra (px)", 24, 72, 42)
modo_espejo = st.sidebar.checkbox("Modo espejo (para cristal de estudio)", value=False)
ppm = st.sidebar.slider("Ritmo de referencia (palabras/min)", 100, 200, 150)

# --- ENTRADA DEL GUION ---
guion_ejemplo = (
    "Buenas tardes. Iniciamos esta emisión informativa desde Bahías de Huatulco.\n\n"
    "En la jornada de hoy revisaremos cómo el ritmo de locución, la postura y el contacto visual "
    "con la lente transforman la credibilidad de un mensaje audiovisual.\n\n"
    "Recuerda respirar en los puntos y aparte, mantener la mirada en la línea roja "
    "y modular la entonación sin acelerar al final de cada frase."
)

guion = st.text_area("Escribe o pega tu guion aquí:", value=guion_ejemplo, height=180)

# --- CÁLCULO RÁPIDO DE DURACIÓN (CONEXIÓN CON EL EJERCICIO ANTERIOR) ---
if guion.strip():
    palabras = len(guion.split())
    minutos_totales = palabras / ppm
    minutos = int(minutos_totales)
    segundos = int((minutos_totales - minutos) * 60)

    col1, col2 = st.columns(2)
    col1.metric("Total de palabras", palabras)
    col2.metric("Duración estimada", f"{minutos} min {segundos} seg")

# --- VISOR INTERACTIVO DEL TELEPROMPTER ---
texto_seguro = html.escape(guion).replace("\n", "<br>")
transform_espejo = "scaleX(-1)" if modo_espejo else "none"

teleprompter_html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<style>
  body {{
    margin: 0;
    background-color: #0E1117;
    color: #FFFFFF;
    font-family: Arial, Helvetica, sans-serif;
    overflow: hidden;
  }}
  .controles {{
    display: flex;
    gap: 10px;
    padding: 12px 16px;
    background-color: #161B22;
    border-bottom: 1px solid #30363D;
    align-items: center;
  }}
  button {{
    background-color: #E63946;
    color: #FFFFFF;
    border: none;
    padding: 8px 18px;
    font-size: 15px;
    font-weight: bold;
    border-radius: 6px;
    cursor: pointer;
  }}
  button.secundario {{
    background-color: #30363D;
  }}
  .atajo {{
    color: #9CA3AF;
    font-size: 13px;
    margin-left: auto;
  }}
  .visor {{
    position: relative;
    height: 400px;
    overflow-y: auto;
    padding: 0 40px;
    scroll-behavior: auto;
  }}
  .linea-guia {{
    position: sticky;
    top: 30%;
    left: 0;
    width: 100%;
    border-top: 2px dashed rgba(230, 57, 70, 0.85);
    pointer-events: none;
    z-index: 10;
  }}
  .contenido {{
    font-size: {tamano_fuente}px;
    line-height: 1.5;
    padding-top: 140px;
    padding-bottom: 320px;
    transform: {transform_espejo};
  }}
</style>
</head>
<body>
  <div class="controles">
    <button id="btn-play" onclick="alternarLectura()">Iniciar lectura</button>
    <button class="secundario" onclick="reiniciar()">Reiniciar</button>
    <span class="atajo">Tip: haz clic en el visor y usa la barra espaciadora para pausar</span>
  </div>

  <div class="visor" id="visor" tabindex="0">
    <div class="linea-guia"></div>
    <div class="contenido" id="contenido">{texto_seguro}</div>
  </div>

  <script>
    const visor = document.getElementById("visor");
    const btnPlay = document.getElementById("btn-play");
    let reproduciendo = false;
    let animacionId = null;
    // Convierte el slider (1-10) a píxeles por fotograma
    const paso = {velocidad} * 0.35;

    function desplazar() {{
      if (!reproduciendo) return;
      visor.scrollTop += paso;
      if (visor.scrollTop + visor.clientHeight >= visor.scrollHeight) {{
        reproduciendo = false;
        btnPlay.textContent = "Iniciar lectura";
        return;
      }}
      animacionId = requestAnimationFrame(desplazar);
    }}

    function alternarLectura() {{
      reproduciendo = !reproduciendo;
      btnPlay.textContent = reproduciendo ? "Pausar" : "Iniciar lectura";
      if (reproduciendo) {{
        desplazar();
      }} else {{
        cancelAnimationFrame(animacionId);
      }}
    }}

    function reiniciar() {{
      reproduciendo = false;
      cancelAnimationFrame(animacionId);
      btnPlay.textContent = "Iniciar lectura";
      visor.scrollTop = 0;
    }}

    visor.addEventListener("keydown", function(e) {{
      if (e.code === "Space") {{
        e.preventDefault();
        alternarLectura();
      }}
    }});
  </script>
</body>
</html>
"""

components.html(teleprompter_html, height=470)
