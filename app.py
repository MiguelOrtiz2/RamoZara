import streamlit as st
from PIL import Image
import os
import time

# --------------------------
# Configuración de la página
# --------------------------
st.set_page_config(
    page_title="Ramo Digital para Zara",
    page_icon="💛",
    layout="centered"
)

# --------------------------
# Fondo bonito usando CSS
# --------------------------
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(to bottom, #fff8dc, #fffacd); /* degradado amarillo suave */
        color: #333333;
        font-family: 'Comic Sans MS', cursive;
    }
    .stButton>button {
        background-color: #ffd700;
        color: #000000;
        font-size: 18px;
    }
    .big-font {
        font-size:28px !important;
        color:#ff69b4;
    }
    .medium-font {
        font-size:22px !important;
        color:#ff4500;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --------------------------
# Mensajes iniciales
# --------------------------
st.markdown('<p class="big-font">💛 Zara, quiero decirte algo especial…</p>', unsafe_allow_html=True)
time.sleep(2)
st.markdown('<p class="medium-font">A pesar de todo lo que hemos pasado, nuestra amistad es la mejor que jamás pude haber deseado. Te quiero muchísimo.</p>', unsafe_allow_html=True)
time.sleep(3)
st.markdown('<p class="medium-font">Desde que te conocí, me hiciste parte de tu vida y aunque yo sea un dramático exagerado, siempre estaré para ti a pesar de todo.</p>', unsafe_allow_html=True)
time.sleep(3)
st.markdown('<p class="medium-font">Todo el tiempo que hemos compartido solo me ha hecho darme cuenta de que jamás tendré una amiga como tú de nuevo y que no quiero mi vida sin ti.</p>', unsafe_allow_html=True)
time.sleep(3)
st.markdown('<p class="big-font">💛 Gracias por todo, Zara 💛</p>', unsafe_allow_html=True)
st.markdown("---")  # línea separadora

# --------------------------
# Configuración de imágenes
# --------------------------
image_folder = os.path.join(os.getcwd(), "images")
image_files = ["foto1.jpg", "foto2.jpg", "foto3.jpg", "foto4.jpg", "foto5.jpg", "foto6.jpg"]

# Verifica si existen las imágenes
for img_file in image_files:
    img_path = os.path.join(image_folder, img_file)
    if not os.path.exists(img_path):
        st.warning(f"No se encontró la imagen: {img_file}")

# --------------------------
# Carrusel de imágenes
# --------------------------
st.markdown("### 🌼 Ramo Digital 🌼")

image_container = st.empty()

# Mostrar imágenes en loop
while True:
    for img_file in image_files:
        img_path = os.path.join(image_folder, img_file)
        if os.path.exists(img_path):
            img = Image.open(img_path)
            image_container.image(img, caption="💛 Momentos especiales 💛", use_column_width=True)
            time.sleep(2)
