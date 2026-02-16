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
    "Curl excéntrico bíceps": "https://eresfitness.com/wp-content/uploads/BICEPS-CURL-concentrica-excentrica.webp",
    "Extensión tríceps excéntrica": "https://www.gladiatorfit.ch/wp-content/uploads/2023/01/Exercice-extensions-triceps-1000x563.jpg",
    "Pronosupinación antebrazo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTp--6JCdbo4h6lyvbGmykoSMvxxCHFni_Lig&s",
    "Flexión y extensión de muñeca": "https://centrorubiovalor.es/wp-content/uploads/2015/01/dibu-1-manos-dentro-del-texto-peque%C3%B1o-copia2.jpg",
    "Face pull": "https://weighttraining.guide/wp-content/uploads/2016/10/Face-pull-resized.png",
    "Y-T-W con mancuernas": "https://i.pinimg.com/474x/ab/db/b6/abdbb6b1dd4d3ab719b93a9c30ba5a20.jpg",
    "Press inclinado": "https://cdn.shopify.com/s/files/1/0269/5551/3900/files/Incline-Barbell-Bench-Press_dc0c6279-d038-44f5-a682-54c2a5e2602c_600x600.png?v=1612137944",
    "Press militar": "https://i.pinimg.com/736x/71/53/6a/71536ae3910f1dc811f5602071d5347b.jpg",
    "Vuelos laterales": "https://eresfitness.com/wp-content/uploads/23161105-Dumbbell-Standing-Bent-Arm-Lateral-raise-female_Shoulders_max.webp",
    "Planchas laterales": "https://mdurance.com/wp-content/uploads/2025/04/imag-ejer1_plancha-lateral.png",
    "Hollow hold": "https://www.verywellfit.com/thmb/AVLV-yzJrm0LBfhxne_QZUXq_K4=/1500x0/filters:no_upscale():max_bytes(150000):strip_icc()/1-a93bf66b95324073840b65e052462c6b.jpg",

    # DÍA 3
    "Step-down (bajar escalón)": "https://www.inspireusafoundation.org/wp-content/uploads/2022/08/step-down-1024x734.png",
    "Sentadilla búlgara": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRZAjNBJ4hpKfzla4522aAH56JNnT3VYAQeeA&s",
    "Peso muerto rumano": "https://cdn.shopify.com/s/files/1/0425/7667/4983/files/2_c9560585-c10c-48ec-a77a-d07a5d1bb3a4.png?v=1706627009",
    "Curl femoral": "https://i.ytimg.com/vi/sRMO3SbTqjk/hq720.jpg?sqp=-oaymwEhCK4FEIIDSFryq4qpAxMIARUAAAAAGAElAADIQj0AgKJD&rs=AOn4CLDpqlb0GpiMtVWRYqmVlcVh2hV8iQ",
    "Extensión cadera polea": "https://i.pinimg.com/736x/30/7d/5a/307d5a6b1de902a32c654ff5b35522d9.jpg",
    "Abducción": "https://eresfitness.com/wp-content/uploads/36121105-Lever-Seated-Hip-Adduction-female_Thighs_max.webp",
    "Dominadas asistidas": "https://eresfitness.com/wp-content/uploads/2020/02/25291105-Assisted-Pull-up-female_Back_max.png",
    "Pull over": "https://www.gladiatorfit.ch/wp-content/uploads/2023/01/pull-over-poulie-1000x563.jpg",
    "Saltos en caja bajos": "https://i.vevor.net/wp-content/uploads/2024/08/box-jumps-benefits.jpg",
    "Farmer walk unilateral": "https://cdn.shopify.com/s/files/1/1633/7705/files/how_to_do_farmers_walk_480x480.jpg?v=1660828382",
    "Pallof press lateral": "https://i.ytimg.com/vi/WJzN_qYd6ec/maxresdefault.jpg",

    # DÍA 4
    "Hack squat / Frontal": "https://eresfitness.com/wp-content/uploads/2020/12/07411105-Sled-Closer-Hack-Squat_Thighs_max.png",
    "Extensión rodilla uni": "https://cdn.shopify.com/s/files/1/0269/5551/3900/files/Single-Leg-Extension_9cf850d1-0b9b-4fb3-8caf-49d438e86db0_600x600.png?v=1612139177",
    "Gemelos sentado + Tibial": "https://static.strengthlevel.com/images/exercises/seated-calf-raise/seated-calf-raise-800.jpg",
    "Curl martillo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQe08VAEKd6u1OnVw8PKyActfm9V0QM3Z2qzQ&s",
    "Press francés": "https://eresfitness.com/wp-content/uploads/2019/05/Press-franc%C3%A9s.jpg.webp",
    "Fondos banco": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTK-3H94G4QY79wiuA5aOeTHPc6odv9k4zlGQ&s",
    "Press pecho plano": "https://eresfitness.com/wp-content/uploads/24401105-Barbell-Bench-Press-female_Chest_max.webp",
    "Remo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQriNjT84Vmv0-AShPzqLlH3ABzbV2YiDKgBA&s",
    "KB carry unilateral": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQQDZPnILwcnNMWBYOPXmUtcVbx2W_4C7q7RA&s",
    "Conos multidireccionales": "https://www.sportlife.es/uploads/s1/97/55/51/9/propiocepcion-y-equilibrio-los-receptores-sensoriales.jpeg",
    "Planchas con arrastre": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQKR2siQYtdyn8aiRAoyqnbRonvSXJZt_mH9A&s"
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
