import streamlit as st

st.set_page_config(page_title="Gym Superador", page_icon="🦵", layout="wide")

# Estilos personalizados para que se vea bien en el celu
st.markdown("""
    <style>
    .stCheckbox { font-size: 20px; }
    .stExpander { border: 1px solid #ff4b4b; border-radius: 10px; margin-bottom: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🏋️ Plan 4 Días Superador")

# --- 1. BASE DE DATOS COMPLETA DE FOTOS (TODOS LOS DÍAS) ---
fotos_ejercicios = {
    # DÍA 1
    "Sentadilla española (Spanish squat)": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRJX3MGggO1NXpq7uwaqixj2oYQpdBsprwxfA&s",
    "Extensión de rodilla unilateral": "https://helysfit.com/wp-content/uploads/2.-Extension-de-cuadriceps-unilateral-en-maquina.png",
    "Curl femoral unilateral": "https://i.ytimg.com/vi/BqmejzlFtp8/maxresdefault.jpg",
    "Tibial anterior en pared": "https://fisiolution.com/wp-content/uploads/2024/09/FOTO-6-MARTA-OK-PERIOTITIS-750x266.jpg",
    "Gemelos excéntricos": "https://i.ytimg.com/vi/q0X_0Dtyg_0/maxresdefault.jpg",
    "Hip thrust pesado": "https://static.strengthlevel.com/images/exercises/hip-thrust/hip-thrust-800.jpg",
    "Abducción cadera": "https://eresfitness.com/wp-content/uploads/36111105-Lever-Seated-Hip-Abduction-female_Hips_max.webp",
    "Polea alta": "https://eresfitness.com/wp-content/uploads/2019/05/Jal%C3%B3n-o-Polea-al-pecho-M%C3%BAsculos-involucrados.jpg.webp",
    "Remo unilateral": "https://www.fuerzaycontrol.com/wp-content/uploads/2009/04/remopolea1mano.jpg",
    "Pallof press": "https://cdn.mos.cms.futurecdn.net/4TeCBowajZkRDRuj46dACX.jpg",
    "Dead bug": "https://ozhelp.org.au/blog/wp-content/uploads/2025/02/Mastering-the-Dead-Bug-Exercise.jpg",
    "Propiocepción Bosu": "https://www.kinedyf.com.ar/wp-content/uploads/2017/09/portada-3.jpg",

    # DÍA 2
    "Curl excéntrico bíceps": "https://img.menshealth.com.mx/wp-content/uploads/2018/12/Dumbbell-Eccentric-Biceps-Curl.jpg",
    "Extensión tríceps excéntrica": "https://www.fitnessprogramer.com/wp-content/uploads/2021/02/Dumbbell-Overhead-Triceps-Extension.gif",
    "Pronosupinación antebrazo": "https://images.squarespace-cdn.com/content/v1/56c78e1740261d76387062f8/1553531336130-C7W2SDBH489T06Y1U9K6/wrist+pronation+supination.JPG",
    "Flexión y extensión de muñeca": "https://i.ytimg.com/vi/vS88mB6X4yY/maxresdefault.jpg",
    "Face pull": "https://cdn.shopify.com/s/files/1/1497/9682/files/Face-Pull-Exercise-Guide-1.jpg",
    "Y-T-W con mancuernas": "https://i.ytimg.com/vi/X_zndW6tFks/maxresdefault.jpg",
    "Press inclinado": "https://i.ytimg.com/vi/57_9fR9t5OQ/maxresdefault.jpg",
    "Press militar": "https://i.ytimg.com/vi/Iun796Xo5O0/maxresdefault.jpg",
    "Vuelos laterales": "https://www.entrenamientos.com/media/cache/exercise_312/uploads/exercise/elevaciones-laterales-de-hombros-con-mancuernas-4786.png",
    "Planchas laterales": "https://i.ytimg.com/vi/Kshv0WofAEY/maxresdefault.jpg",
    "Hollow hold": "https://i.ytimg.com/vi/LlV8f_Oosf8/maxresdefault.jpg",

    # DÍA 3
    "Step-down (bajar escalón)": "https://squatuniversity.com/wp-content/uploads/2017/04/petersen-step-up.jpg",
    "Sentadilla búlgara": "https://i.ytimg.com/vi/2C-uNgKwPLE/maxresdefault.jpg",
    "Peso muerto rumano": "https://www.strengthlog.com/wp-content/uploads/2020/03/Romanian-deadlift.jpg",
    "Curl femoral": "https://www.entrenamientos.com/media/cache/exercise_312/uploads/exercise/curl-femoral-en-maquina-sentado-5551.png",
    "Extensión cadera polea": "https://i.ytimg.com/vi/A_P0L1X0XkQ/maxresdefault.jpg",
    "Abducción": "https://www.entrenamientos.com/media/cache/exercise_312/uploads/exercise/abduccion-de-la-cadera-de-pie-en-polea-baja-2627.png",
    "Dominadas asistidas": "https://i.ytimg.com/vi/8L6M0zH_N5U/maxresdefault.jpg",
    "Pull over": "https://i.ytimg.com/vi/N6v4_B3q99E/maxresdefault.jpg",
    "Saltos en caja bajos": "https://i.ytimg.com/vi/asvUvW9N27M/maxresdefault.jpg",
    "Farmer walk unilateral": "https://i.ytimg.com/vi/vO8V_X8yYvI/maxresdefault.jpg",
    "Pallof press lateral": "https://i.ytimg.com/vi/0p-mB_n-1P0/maxresdefault.jpg",

    # DÍA 4
    "Hack squat / Frontal": "https://i.ytimg.com/vi/Ed_O7S8B1qM/maxresdefault.jpg",
    "Extensión rodilla uni": "https://helysfit.com/wp-content/uploads/2.-Extension-de-cuadriceps-unilateral-en-maquina.png",
    "Gemelos sentado + Tibial": "https://i.ytimg.com/vi/6uMWhw5vA68/maxresdefault.jpg",
    "Curl martillo": "https://i.ytimg.com/vi/p8uX51_xJ2U/maxresdefault.jpg",
    "Press francés": "https://i.ytimg.com/vi/XunOshY5hRk/maxresdefault.jpg",
    "Fondos banco": "https://i.ytimg.com/vi/0326dbGoeS0/maxresdefault.jpg",
    "Press pecho plano": "https://i.ytimg.com/vi/86p6jW_i2W8/maxresdefault.jpg",
    "Remo": "https://i.ytimg.com/vi/GZbfZ033f74/maxresdefault.jpg",
    "KB carry unilateral": "https://i.ytimg.com/vi/rE39_O7eD2w/maxresdefault.jpg",
    "Conos multidireccionales": "https://i.ytimg.com/vi/P4F4f9l5-k4/maxresdefault.jpg",
    "Planchas con arrastre": "https://i.ytimg.com/vi/N6fUvR08P9g/maxresdefault.jpg"
}

# --- 2. BASE DE DATOS DE RUTINA CON OBJETIVOS (Series, Reps, Tiempo) ---
# He configurado valores estándar para rehabilitación/fuerza.
rutina_detalle = {
    "🟢 DÍA 1: Rodilla + Glúteos": [
        ("Sentadilla española (Spanish squat)", "3 series de 45 seg (Isométrico)"),
        ("Extensión de rodilla unilateral", "3 series de 12 reps (Tempo 3-1-3)"),
        ("Curl femoral unilateral", "3 series de 10 reps"),
        ("Tibial anterior en pared", "3 series de 15 reps"),
        ("Gemelos excéntricos", "3 series de 12 reps controladas"),
        ("Hip thrust pesado", "4 series de 8 reps"),
        ("Abducción cadera", "3 series de 15 reps"),
        ("Polea alta", "3 series de 12 reps"),
        ("Remo unilateral", "3 series de 10 reps por lado"),
        ("Pallof press", "3 series de 30 seg por lado"),
        ("Dead bug", "3 series de 12 reps (lento)"),
        ("Propiocepción Bosu", "3 series de 45 seg")
    ],
    "🟡 DÍA 2: Codo + Pecho + Hombro": [
        ("Curl excéntrico bíceps", "3 series de 10 reps (Bajada de 4 seg)"),
        ("Extensión tríceps excéntrica", "3 series de 10 reps"),
        ("Pronosupinación antebrazo", "3 series de 15 reps"),
        ("Flexión y extensión de muñeca", "3 series de 15 reps"),
        ("Face pull", "3 series de 12 reps"),
        ("Y-T-W con mancuernas", "3 series de 10 reps"),
        ("Press inclinado", "4 series de 8-10 reps"),
        ("Press militar", "3 series de 10 reps"),
        ("Vuelos laterales", "3 series de 15 reps"),
        ("Planchas laterales", "3 series de 45 seg por lado"),
        ("Hollow hold", "3 series de 30 seg")
    ],
    "🔵 DÍA 3: Cadena Posterior": [
        ("Step-down (bajar escalón)", "3 series de 12 reps controladas"),
        ("Sentadilla búlgara", "3 series de 8 reps por lado"),
        ("Peso muerto rumano", "4 series de 10 reps"),
        ("Curl femoral", "3 series de 12 reps"),
        ("Extensión cadera polea", "3 series de 15 reps"),
        ("Abducción", "3 series de 15 reps"),
        ("Dominadas asistidas", "3 series al fallo técnico"),
        ("Pull over", "3 series de 12 reps"),
        ("Saltos en caja bajos", "3 series de 8 saltos"),
        ("Farmer walk unilateral", "3 series de 30 metros"),
        ("Pallof press lateral", "3 series de 30 seg")
    ],
    "🔴 DÍA 4: Fuerza Global": [
        ("Hack squat / Frontal", "4 series de 8 reps"),
        ("Extensión rodilla uni", "3 series de 12 reps"),
        ("Gemelos sentado + Tibial", "3 series de 15 reps"),
        ("Curl martillo", "3 series de 10 reps"),
        ("Press francés", "3 series de 12 reps"),
        ("Fondos banco", "3 series de 10-12 reps"),
        ("Press pecho plano", "4 series de 8 reps"),
        ("Remo", "3 series de 10 reps"),
        ("KB carry unilateral", "3 series de 45 seg"),
        ("Conos multidireccionales", "3 rondas de 1 min"),
        ("Planchas con arrastre", "3 series de 10 arrastres")
    ]
}

# --- 3. LÓGICA DE LA APP ---
st.title("💪 Gym Superador Pro")

dia_actual = st.selectbox("📅 ¿Qué toca entrenar hoy?", list(rutina_detalle.keys()))

st.sidebar.warning("💎 **Protocolo Oro Final:**\n- 2×30 seg sentadilla isométrica\n- 2×30 seg wall sit\n- 2×30 seg plancha")

# Cronómetro simple en el sidebar
st.sidebar.subheader("⏱️ Cronómetro Descanso")
t = st.sidebar.number_input("Segundos:", value=60)
if st.sidebar.button("¡Empezar descanso!"):
    with st.empty():
        while t > 0:
            st.sidebar.write(f"⏳ Quedan: {t} seg")
            import time
            time.sleep(1)
            t -= 1
        st.sidebar.success("🔔 ¡A darle!")

datos_finales = []

for ejercicio, objetivo in rutina_detalle[dia_actual]:
    with st.expander(f"🔹 {ejercicio}"):
        # Mostramos el OBJETIVO en grande
        st.info(f"🎯 **Objetivo:** {objetivo}")
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            check = st.checkbox("Completado", key=f"check_{ejercicio}")
            url_foto = fotos_ejercicios.get(ejercicio, "https://via.placeholder.com/400x300.png?text=Ver+Tecnica")
            if st.button("📸 Ver ejemplo técnico", key=f"btn_{ejercicio}"):
                st.image(url_foto, use_container_width=True)
        
        with col2:
            peso = st.text_input("Peso/Carga", key=f"p_{ejercicio}", placeholder="Ej: 30kg")
            dolor = st.select_slider("Dolor", options=["0", "1", "2", "3"], key=f"d_{ejercicio}")
            notas = st.text_area("Notas", key=f"n_{ejercicio}", height=70)
            
            if check:
                datos_finales.append({
                    "Fecha": date.today(),
                    "Ejercicio": ejercicio,
                    "Carga": peso,
                    "Nivel Dolor": dolor,
                    "Notas": notas
                })

st.divider()

# --- 4. BOTÓN DE FINALIZACIÓN Y GUARDADO ---
if st.button("✅ Finalizar Sesión"):
    st.balloons()
    if datos_finales:
        df = pd.DataFrame(datos_finales)
        st.success("¡Sesión completada y guardada temporalmente!")
        st.dataframe(df)
        
        # Botón de descarga real
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Descargar histórico (Excel/CSV)", 
            data=csv, 
            file_name=f"entrenamiento_{date.today()}.csv", 
            mime="text/csv"
        )
    else:
        st.error("No marcaste ningún ejercicio como completado.")

# --- 5. CONEXIÓN PARA EL CELULAR (AGREGAR ESTO AL FINAL) ---
from pyngrok import ngrok

# Esto crea el link para usar en el gimnasio
try:
    # Cerramos conexiones viejas para que no de error si reiniciamos mucho
    ngrok.kill() 
    # Abrimos el túnel en el puerto 8501 (el que usa Streamlit)
    public_url = ngrok.connect(8501).public_url
    
    # Mostramos el link en la barra lateral para que lo encuentres fácil
    st.sidebar.markdown("---")
    st.sidebar.subheader("📱 Link para el Gimnasio")
    st.sidebar.code(public_url)
    st.sidebar.info("Copiá este link y abrilo en el navegador de tu celu.")
except Exception as e:
    # Si hay un error (ej. falta el token), que no rompa la app
    st.sidebar.error("No se pudo crear el link externo.")