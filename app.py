import streamlit as st
import pandas as pd
from datetime import date
import time

st.set_page_config(page_title="Gym Superador Pro v2", page_icon="💪", layout="wide")

st.markdown("""
    <style>
    .stCheckbox { font-size: 20px; }
    .stExpander { border: 1px solid #ff4b4b; border-radius: 10px; margin-bottom: 10px; }
    </style>
    """, unsafe_allow_html=True)

# ── DATOS ──────────────────────────────────────────────────────────────────────

fotos_ejercicios = {
    # DÍA 1 — Rodilla + Glúteos
    "Terminal Knee Extension (TKE)": "https://i.ytimg.com/vi/WEcLkuvcMZc/hqdefault.jpg",
    "Sentadilla española (Spanish squat)": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRJX3MGggO1NXpq7uwaqixj2oYQpdBsprwxfA&s",
    "Prensa de pierna unilateral": "https://static.strengthlevel.com/images/exercises/single-leg-press/single-leg-press-800.jpg",
    "Leg curl sentado en máquina": "https://static.strengthlevel.com/images/exercises/seated-leg-curl/seated-leg-curl-800.jpg",
    "Tibial anterior en pared": "https://fisiolution.com/wp-content/uploads/2024/09/FOTO-6-MARTA-OK-PERIOTITIS-750x266.jpg",
    "Prensa de gemelos (leg press)": "https://static.strengthlevel.com/images/exercises/sled-press-calf-raise/sled-press-calf-raise-800.jpg",
    "Hip thrust pesado": "https://static.strengthlevel.com/images/exercises/hip-thrust/hip-thrust-800.jpg",
    "Abducción en máquina": "https://eresfitness.com/wp-content/uploads/36111105-Lever-Seated-Hip-Abduction-female_Hips_max.webp",
    "Polea alta / Jalón al pecho": "https://eresfitness.com/wp-content/uploads/2019/05/Jal%C3%B3n-o-Polea-al-pecho-M%C3%BAsculos-involucrados.jpg.webp",
    "Cable woodchop": "https://weighttraining.guide/wp-content/uploads/2017/06/Cable-wood-chop-resized.png",
    "Crunch en polea alta": "https://i.pinimg.com/736x/6e/88/ed/6e88edf2aa0af2716dde54d389e10f8e.jpg",
    # DÍA 2 — Codo + Pecho + Hombros
    "Curl en polea baja": "https://static.strengthlevel.com/images/exercises/cable-bicep-curl/cable-bicep-curl-800.jpg",
    "Pushdown en polea (tríceps)": "https://static.strengthlevel.com/images/exercises/tricep-pushdown/tricep-pushdown-800.jpg",
    "Pronosupinación antebrazo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTp--6JCdbo4h6lyvbGmykoSMvxxCHFni_Lig&s",
    "Flexión y extensión de muñeca": "https://centrorubiovalor.es/wp-content/uploads/2015/01/dibu-1-manos-dentro-del-texto-peque%C3%B1o-copia2.jpg",
    "Face pull": "https://weighttraining.guide/wp-content/uploads/2016/10/Face-pull-resized.png",
    "Rear delt fly en máquina": "https://static.strengthlevel.com/images/exercises/machine-reverse-fly/machine-reverse-fly-800.jpg",
    "Press inclinado": "https://cdn.shopify.com/s/files/1/0269/5551/3900/files/Incline-Barbell-Bench-Press_dc0c6279-d038-44f5-a682-54c2a5e2602c_600x600.png?v=1612137944",
    "Press militar en máquina": "https://static.strengthlevel.com/images/exercises/machine-shoulder-press/machine-shoulder-press-800.jpg",
    "Vuelos laterales en máquina": "https://static.strengthlevel.com/images/exercises/machine-lateral-raise/machine-lateral-raise-800.jpg",
    "Aperturas en máquina (Chest Fly)": "https://static.strengthlevel.com/images/exercises/machine-chest-fly/machine-chest-fly-800.jpg",
    "Planchas laterales": "https://mdurance.com/wp-content/uploads/2025/04/imag-ejer1_plancha-lateral.png",
    "Ab wheel rollout": "https://weighttraining.guide/wp-content/uploads/2016/10/wheel-rollout-resized.png",
    # DÍA 3 — Cadena Posterior
    "Sumo deadlift": "https://www.soletreadmills.com/cdn/shop/articles/A_3D_image_of_a_woman_performing_sumo_deadlifts.png?crop=center&height=1200&v=1747153466&width=1200",
    "Sentadilla búlgara": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRZAjNBJ4hpKfzla4522aAH56JNnT3VYAQeeA&s",
    "Peso muerto rumano": "https://cdn.shopify.com/s/files/1/0425/7667/4983/files/2_c9560585-c10c-48ec-a77a-d07a5d1bb3a4.png?v=1706627009",
    "Leg curl acostado en máquina": "https://static.strengthlevel.com/images/exercises/lying-leg-curl/lying-leg-curl-800.jpg",
    "Cable kickback (glúteo)": "https://cdn.athlemove.com/0f482ea6-18ef-455b-812e-65425b078110.webp?width=3840&signature=309395eba6d408e2a03325d071f972c42d2c6d06cd8409df6eec8b08e3659964",
    "Extensión cadera polea": "https://static.strengthlevel.com/images/exercises/cable-hip-extension/cable-hip-extension-800.jpg",
    "Aducción en máquina": "https://eresfitness.com/wp-content/uploads/36121105-Lever-Seated-Hip-Adduction-female_Thighs_max.webp",
    "Dominadas asistidas": "https://eresfitness.com/wp-content/uploads/2020/02/25291105-Assisted-Pull-up-female_Back_max.png",
    "Pull over en polea": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRuMwaCpd2sFFdY3d_bOCXJfT2E143jW-ubFw&s",
    "Copenhagen plank": "https://i0.wp.com/e3rehab.com/wp-content/uploads/2024/05/Copenhagen-Plank-on-Box-scaled.jpg?fit=2560%2C1440&ssl=1",
    "Cable pull-through": "https://weighttraining.guide/wp-content/uploads/2016/10/Cable-Pull-Through-resized.png",
    # DÍA 4 — Fuerza Global
    "Hack squat en máquina": "https://eresfitness.com/wp-content/uploads/2020/12/07411105-Sled-Closer-Hack-Squat_Thighs_max.png",
    "Reverse Nordic (cuádriceps)": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT0ZJRn9BctSDY0rIi7UuoxkU_bGK6H6VIrfg&s",
    "Hip thrust unilateral": "https://i.pinimg.com/736x/6e/8d/2b/6e8d2b717f7c751c16447ab7e9525b35.jpg",
    "Gemelos en máquina sentado": "https://static.strengthlevel.com/images/exercises/seated-calf-raise/seated-calf-raise-800.jpg",
    "Curl en barra Z": "https://static.strengthlevel.com/images/exercises/ez-bar-curl/ez-bar-curl-800.jpg",
    "Extensión tríceps en polea": "https://static.strengthlevel.com/images/exercises/cable-overhead-tricep-extension/cable-overhead-tricep-extension-800.jpg",
    "Press pecho en máquina": "https://static.strengthlevel.com/images/exercises/chest-press/chest-press-800.jpg",
    "Remo sentado en máquina": "https://static.strengthlevel.com/images/exercises/seated-cable-row/seated-cable-row-800.jpg",
    "Curl martillo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQe08VAEKd6u1OnVw8PKyActfm9V0QM3Z2qzQ&s",
    "Prensa de piernas (finisher)": "https://eresfitness.com/wp-content/uploads/2020/12/07391105-Sled-45%C2%B0-Leg-Press_Hips_max.png",
    "Plancha lastrada": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQKR2siQYtdyn8aiRAoyqnbRonvSXJZt_mH9A&s",
}

rutina_detalle = {
    "🟢 DÍA 1: Rodilla + Glúteos": [
        ("Terminal Knee Extension (TKE)",      "3 series de 15 reps con banda (activación VMO — hacer SIEMPRE primero)"),
        ("Sentadilla española (Spanish squat)", "3 series de 45 seg (Isométrico)"),
        ("Prensa de pierna unilateral",         "4 series de 10 reps por lado (pies BAJOS y juntos = VMO/cuádriceps; pies ALTOS y separados = glúteos)"),
        ("Leg curl sentado en máquina",         "3 series de 12 reps (bajada 4 seg — fase excéntrica clave para rodilla)"),
        ("Tibial anterior en pared",            "3 series de 15 reps"),
        ("Prensa de gemelos (leg press)",       "4 series de 15 reps"),
        ("Hip thrust pesado",                   "4 series de 8 reps"),
        ("Abducción en máquina",                "3 series de 15 reps"),
        ("Polea alta / Jalón al pecho",         "3 series de 12 reps"),
        ("Cable woodchop",                      "3 series de 12 reps por lado (anti-rotación + fuerza core)"),
        ("Crunch en polea alta",                 "3 series de 15 reps"),
    ],
    "🟡 DÍA 2: Codo + Pecho + Hombros": [
        ("Curl en polea baja",                  "4 series de 12 reps"),
        ("Pushdown en polea (tríceps)",          "4 series de 12 reps"),
        ("Pronosupinación antebrazo",            "3 series de 15 reps"),
        ("Flexión y extensión de muñeca",       "3 series de 15 reps"),
        ("Face pull",                            "3 series de 15 reps"),
        ("Rear delt fly en máquina",             "4 series de 12 reps (deltoides posterior — sube peso cada semana)"),
        ("Press inclinado",                      "4 series de 8-10 reps"),
        ("Press militar en máquina",            "4 series de 10 reps"),
        ("Vuelos laterales en máquina",         "3 series de 15 reps"),
        ("Aperturas en máquina (Chest Fly)",    "3 series de 12 reps"),
        ("Planchas laterales",                  "3 series de 45 seg por lado"),
        ("Ab wheel rollout",                    "3 series de 10 reps"),
    ],
    "🔵 DÍA 3: Cadena Posterior": [
        ("Sumo deadlift",                       "4 series de 8 reps"),
        ("Sentadilla búlgara",                  "4 series de 8 reps por lado"),
        ("Peso muerto rumano",                  "4 series de 10 reps"),
        ("Leg curl acostado en máquina",        "3 series de 12 reps (bajada 4 seg — fase excéntrica clave para rodilla)"),
        ("Cable kickback (glúteo)",             "3 series de 15 reps por lado"),
        ("Extensión cadera polea",              "3 series de 15 reps"),
        ("Aducción en máquina",                 "3 series de 15 reps"),
        ("Dominadas asistidas",                 "3 series al fallo técnico"),
        ("Pull over en polea",                  "3 series de 12 reps"),
        ("Copenhagen plank",                    "3 series de 30 seg por lado"),
        ("Cable pull-through",                  "4 series de 12 reps (glúteo + isquio en longitud máxima — cadera atrás, no doblar la espalda)"),
    ],
    "🔴 DÍA 4: Fuerza Global": [
        ("Hack squat en máquina",               "4 series de 8 reps (rodillas rastrean sobre los pies — pies más altos = menos estrés patelofemoral)"),
        ("Reverse Nordic (cuádriceps)",         "3 series de 8 reps (controlado, sin rebote)"),
        ("Hip thrust unilateral",               "3 series de 10 reps por lado"),
        ("Gemelos en máquina sentado",          "4 series de 15 reps"),
        ("Curl en barra Z",                     "4 series de 10 reps"),
        ("Extensión tríceps en polea",           "4 series de 12 reps"),
        ("Press pecho en máquina",              "4 series de 8 reps"),
        ("Remo sentado en máquina",             "4 series de 10 reps"),
        ("Curl martillo",                       "3 series de 10 reps"),
        ("Prensa de piernas (finisher)",        "2 series de 6 reps con máximo peso posible"),
        ("Plancha lastrada",                    "3 series de 45 seg"),
    ],
}

# ── APP ────────────────────────────────────────────────────────────────────────

st.title("💪 Gym Superador Pro v2")

dia_actual = st.selectbox("📅 ¿Qué toca entrenar hoy?", list(rutina_detalle.keys()))

# ── Sidebar ──
st.sidebar.warning(
    "💎 **Protocolo Oro Final:**\n"
    "- 2×30 seg TKE con banda (cada pierna)\n"
    "- 2×30 seg sentadilla isométrica\n"
    "- 2×30 seg plancha"
)

st.sidebar.subheader("⏱️ Cronómetro Descanso")
segundos = st.sidebar.number_input("Segundos:", value=60, min_value=1, step=5)
if st.sidebar.button("▶ Iniciar descanso"):
    timer_placeholder = st.sidebar.empty()
    for restante in range(int(segundos), 0, -1):
        color = "🟢" if restante > 10 else "🔴"
        timer_placeholder.markdown(f"## {color} {restante} seg")
        time.sleep(1)
    timer_placeholder.success("🔔 ¡A darle!")

# ── Ejercicios ──
datos_finales = []

for ejercicio, objetivo in rutina_detalle[dia_actual]:
    with st.expander(f"🔹 {ejercicio}"):
        st.info(f"🎯 **Objetivo:** {objetivo}")

        col1, col2 = st.columns([1, 1])

        with col1:
            check = st.checkbox("✅ Completado", key=f"check_{ejercicio}")
            url_foto = fotos_ejercicios.get(ejercicio, "")
            if url_foto:
                if st.button("📸 Ver técnica", key=f"btn_{ejercicio}"):
                    st.image(url_foto, use_container_width=True)

        with col2:
            peso = st.text_input("🏋️ Peso/Carga", key=f"p_{ejercicio}", placeholder="Ej: 30 kg")
            dolor = st.select_slider("😣 Dolor", options=["0 - Sin dolor", "1 - Leve", "2 - Moderado", "3 - Fuerte"], key=f"d_{ejercicio}")
            notas = st.text_area("📝 Notas", key=f"n_{ejercicio}", height=70)

        if check:
            datos_finales.append({
                "Fecha": date.today(),
                "Ejercicio": ejercicio,
                "Carga": peso,
                "Nivel Dolor": dolor,
                "Notas": notas,
            })

st.divider()

# ── Finalizar sesión ──
if st.button("✅ Finalizar Sesión", use_container_width=True):
    if datos_finales:
        st.balloons()
        df = pd.DataFrame(datos_finales)
        st.success(f"¡Sesión completada! {len(datos_finales)} ejercicios registrados.")
        st.dataframe(df, use_container_width=True)
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Descargar sesión (CSV)",
            data=csv,
            file_name=f"entrenamiento_{date.today()}.csv",
            mime="text/csv",
            use_container_width=True,
        )
    else:
        st.error("No marcaste ningún ejercicio como completado.")

# ── Link para el celular (ngrok) ──
try:
    from pyngrok import ngrok
    ngrok.kill()
    public_url = ngrok.connect(8501).public_url
    st.sidebar.markdown("---")
    st.sidebar.subheader("📱 Link para el Gimnasio")
    st.sidebar.code(public_url)
    st.sidebar.info("Copiá este link y abrilo en el navegador de tu celu.")
except Exception:
    pass
