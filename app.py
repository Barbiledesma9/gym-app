import streamlit as st
import pandas as pd
from datetime import date
import time
import json
import pathlib
import calendar as cal_module

st.set_page_config(page_title="Rutina Barbie", page_icon="💪", layout="centered")

# ── CSS MOBILE-FIRST ──────────────────────────────────────────────────────────
st.markdown("""
    <style>
    .block-container {
        max-width: 500px !important;
        padding: 0.75rem 1rem 3rem 1rem !important;
    }
    .stButton > button {
        min-height: 48px;
        font-size: 17px;
        width: 100%;
        border-radius: 14px;
        font-weight: 600;
        margin-top: 4px;
    }
    .stCheckbox label { font-size: 18px; padding: 6px 0; }
    .stTextInput input { font-size: 16px; border-radius: 10px; }
    .stTextArea textarea { font-size: 15px; border-radius: 10px; }
    .stExpander { border: 1px solid #333; border-radius: 14px; margin-bottom: 10px; }
    div[role="radiogroup"] label { font-size: 15px !important; font-weight: 600 !important; }
    div[role="radiogroup"] { gap: 6px; }
    .score-big { font-size: 52px; font-weight: 900; text-align: center; color: #ff4b4b; padding: 10px 0; }
    .progress-label { font-size: 15px; text-align: center; color: #aaa; margin-bottom: 12px; }
    h1 { font-size: 1.5rem !important; margin-bottom: 0.25rem !important; }
    h2 { font-size: 1.25rem !important; }
    h3 { font-size: 1.1rem !important; }
    </style>
""", unsafe_allow_html=True)

# ── DATOS ─────────────────────────────────────────────────────────────────────

fotos_ejercicios = {
    # DÍA 1 — Cuádriceps + Rodilla
    "Terminal Knee Extension (TKE)": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRJU0MSBAZA9DbWrMHr29ExhyrzskeJR65mGV-oLcHReJZsxJQwSfQV-5mQ&s=10",
    "Sentadilla española (Spanish squat)": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRJX3MGggO1NXpq7uwaqixj2oYQpdBsprwxfA&s",
    "Sentadilla frontal con barra": "https://static.strengthlevel.com/images/exercises/front-squat/front-squat-800.jpg",
    "Prensa de pierna unilateral": "https://static.strengthlevel.com/images/exercises/single-leg-press/single-leg-press-800.jpg",
    "Zancada frontal con mancuernas": "https://static.strengthlevel.com/images/exercises/dumbbell-lunge/dumbbell-lunge-800.jpg",
    "Extensión de cuádriceps en máquina": "https://static.strengthlevel.com/images/exercises/leg-extension/leg-extension-800.jpg",
    "Leg curl sentado en máquina": "https://static.strengthlevel.com/images/exercises/seated-leg-curl/seated-leg-curl-800.jpg",
    "Tibial anterior en pared": "https://fisiolution.com/wp-content/uploads/2024/09/FOTO-6-MARTA-OK-PERIOTITIS-750x266.jpg",
    "Prensa de gemelos (leg press)": "https://static.strengthlevel.com/images/exercises/sled-press-calf-raise/sled-press-calf-raise-800.jpg",
    "Gemelos en máquina sentado": "https://static.strengthlevel.com/images/exercises/seated-calf-raise/seated-calf-raise-800.jpg",
    "Abducción en máquina": "https://eresfitness.com/wp-content/uploads/36111105-Lever-Seated-Hip-Abduction-female_Hips_max.webp",
    "Plancha con elevación de pierna alterna": "https://static.strengthlevel.com/images/exercises/plank/plank-800.jpg",

    # DÍA 2 — Empuje: Pecho + Hombro + Tríceps + Core (con protocolo de codo)
    "Extensión de codo con banda (activación)": "https://static.strengthlevel.com/images/exercises/tricep-pushdown/tricep-pushdown-800.jpg",
    "Press banca con barra": "https://static.strengthlevel.com/images/exercises/bench-press/bench-press-800.jpg",
    "Press inclinado con mancuernas": "https://static.strengthlevel.com/images/exercises/incline-dumbbell-bench-press/incline-dumbbell-bench-press-800.jpg",
    "Press militar con barra": "https://static.strengthlevel.com/images/exercises/shoulder-press/shoulder-press-800.jpg",
    "Elevaciones laterales con mancuerna": "https://static.strengthlevel.com/images/exercises/dumbbell-lateral-raise/dumbbell-lateral-raise-800.jpg",
    "Press cerrado con mancuernas (agarre neutro)": "https://static.strengthlevel.com/images/exercises/close-grip-dumbbell-bench-press/close-grip-dumbbell-bench-press-800.jpg",
    "Aperturas con mancuernas (Dumbbell Fly)": "https://static.strengthlevel.com/images/exercises/dumbbell-fly/dumbbell-fly-800.jpg",
    "Pushdown en polea (tríceps)": "https://static.strengthlevel.com/images/exercises/tricep-pushdown/tricep-pushdown-800.jpg",
    "Extensión de tríceps en polea alta (codo protegido)": "https://static.strengthlevel.com/images/exercises/cable-overhead-tricep-extension/cable-overhead-tricep-extension-800.jpg",
    "Face pull": "https://static.strengthlevel.com/images/exercises/face-pull/face-pull-800.jpg",
    "Ab wheel rollout": "https://static.strengthlevel.com/images/exercises/ab-wheel-rollout/ab-wheel-rollout-800.jpg",
    "Planchas laterales": "https://mdurance.com/wp-content/uploads/2025/04/imag-ejer1_plancha-lateral.png",

    # DÍA 3 — Posterior: Glúteo + Isquios + Zona Media
    "Peso muerto rumano con barra": "https://cdn.shopify.com/s/files/1/0425/7667/4983/files/2_c9560585-c10c-48ec-a77a-d07a5d1bb3a4.png?v=1706627009",
    "Hip thrust pesado": "https://static.strengthlevel.com/images/exercises/hip-thrust/hip-thrust-800.jpg",
    "Sentadilla búlgara con mancuernas": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRZAjNBJ4hpKfzla4522aAH56JNnT3VYAQeeA&s",
    "Nordic curl (excéntrico)": "https://static.strengthlevel.com/images/exercises/nordic-hamstring-curl/nordic-hamstring-curl-800.jpg",
    "Leg curl acostado en máquina": "https://static.strengthlevel.com/images/exercises/lying-leg-curl/lying-leg-curl-800.jpg",
    "Cable pull-through": "https://static.strengthlevel.com/images/exercises/cable-pull-through/cable-pull-through-800.jpg",
    "Hip thrust unilateral": "https://static.strengthlevel.com/images/exercises/single-leg-hip-thrust/single-leg-hip-thrust-800.jpg",
    "Zancada lateral con mancuernas": "https://static.strengthlevel.com/images/exercises/side-lunge/side-lunge-800.jpg",
    "Aducción en máquina": "https://eresfitness.com/wp-content/uploads/36121105-Lever-Seated-Hip-Adduction-female_Thighs_max.webp",
    "Pallof press (anti-rotación)": "https://static.strengthlevel.com/images/exercises/pallof-press/pallof-press-800.jpg",

    # DÍA 4 — Tracción: Espalda + Bíceps + Core (con protección de codo/muñeca)
    "Dominadas asistidas": "https://eresfitness.com/wp-content/uploads/2020/02/25291105-Assisted-Pull-up-female_Back_max.png",
    "Remo en máquina inclinada": "https://static.strengthlevel.com/images/exercises/t-bar-row/t-bar-row-800.jpg",
    "Polea alta / Jalón al pecho": "https://static.strengthlevel.com/images/exercises/lat-pulldown/lat-pulldown-800.jpg",
    "Remo sentado en máquina": "https://static.strengthlevel.com/images/exercises/seated-cable-row/seated-cable-row-800.jpg",
    "Pull over en polea": "https://mundoentrenamiento.com/wp-content/uploads/2021/07/pull-over-polea-alta.png",
    "Curl en barra Z": "https://static.strengthlevel.com/images/exercises/ez-bar-curl/ez-bar-curl-800.jpg",
    "Curl martillo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQe08VAEKd6u1OnVw8PKyActfm9V0QM3Z2qzQ&s",
    "Curl inverso en polea baja (protección de codo)": "https://static.strengthlevel.com/images/exercises/reverse-cable-curl/reverse-cable-curl-800.jpg",
    "Crunch en polea alta": "https://i.pinimg.com/736x/6e/88/ed/6e88edf2aa0af2716dde54d389e10f8e.jpg",
    "Cable woodchop": "https://weighttraining.guide/wp-content/uploads/2017/06/Cable-wood-chop-resized.png",

    # DÍA 5 — Fuerza Global: Pierna Pesada + Core Intenso
    "Peso muerto convencional con barra": "https://static.strengthlevel.com/images/exercises/deadlift/deadlift-800.jpg",
    "Sentadilla goblet pesada con mancuerna": "https://static.strengthlevel.com/images/exercises/goblet-squat/goblet-squat-800.jpg",
    "Zancada caminando con mancuernas": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTYu_oI6e8HP0BFnOgFL5I2UG_HBI_G-tJRbSRhPC2RFA&s=10",
    "Prensa de piernas (finisher)": "https://static.strengthlevel.com/images/exercises/sled-leg-press/sled-leg-press-800.jpg",
    "Gemelos de pie con barra": "https://static.strengthlevel.com/images/exercises/barbell-calf-raise/barbell-calf-raise-800.jpg",
    "Elevación de rodillas colgado": "https://static.strengthlevel.com/images/exercises/hanging-leg-raise/hanging-leg-raise-800.jpg",
    "Plancha lastrada": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQKR2siQYtdyn8aiRAoyqnbRonvSXJZt_mH9A&s",
    "Russian twist con disco": "https://static.strengthlevel.com/images/exercises/russian-twist/russian-twist-800.jpg",
}

rutina_detalle = {
    "🟢 DÍA 1: Cuádriceps + Rodilla": [
        ("Terminal Knee Extension (TKE)",       "3 series de 15 reps con banda (activación VMO — hacer SIEMPRE primero)"),
        ("Sentadilla española (Spanish squat)",  "3 series de 45 seg (Isométrico)"),
        ("Sentadilla frontal con barra",         "4 series de 6 reps (muy potente, cuádriceps dominante, torso erguido, rodillas sobre los pies — reemplaza al hack)"),
        ("Prensa de pierna unilateral",          "4 series de 10 reps por lado (pies BAJOS y juntos = VMO/cuádriceps)"),
        ("Zancada frontal con mancuernas",       "3 series de 10 reps por lado (controlada, sin rebote)"),
        ("Extensión de cuádriceps en máquina",   "3 series de 15 reps (rango medio, sin bloqueo total — aislamiento puntual de cuádriceps)"),
        ("Leg curl sentado en máquina",          "3 series de 12 reps (bajada 4 seg — fase excéntrica clave para rodilla)"),
        ("Tibial anterior en pared",             "3 series de 15 reps"),
        ("Prensa de gemelos (leg press)",        "4 series de 15 reps (gastrocnemio)"),
        ("Gemelos en máquina sentado",           "3 series de 15 reps (sóleo)"),
        ("Abducción en máquina",                 "3 series de 15 reps (glúteo medio)"),
        ("Plancha con elevación de pierna alterna", "3 series de 12 reps por lado (core + estabilidad de cadera)"),
    ],
    "🟡 DÍA 2: Empuje — Pecho + Hombro + Tríceps + Core": [
        ("Extensión de codo con banda (activación)", "3 series de 15 reps con banda liviana (activación del codo — hacer SIEMPRE primero, sin dolor)"),
        ("Press banca con barra",                "4 series de 6 reps (potencia — sube peso cada semana)"),
        ("Press inclinado con mancuernas",       "4 series de 10 reps"),
        ("Press militar con barra",              "4 series de 6 reps"),
        ("Elevaciones laterales con mancuerna",  "4 series de 15 reps"),
        ("Press cerrado con mancuernas (agarre neutro)", "3 series de 10 reps (pecho + tríceps, agarre neutro — reemplaza a los fondos, no lastima el codo)"),
        ("Aperturas con mancuernas (Dumbbell Fly)", "3 series de 12 reps"),
        ("Pushdown en polea (tríceps)",          "4 series de 12 reps"),
        ("Extensión de tríceps en polea alta (codo protegido)", "3 series de 12 reps (cuerda, tensión constante — más suave para el codo que la extensión con mancuerna)"),
        ("Face pull",                            "3 series de 15 reps (deltoides posterior)"),
        ("Ab wheel rollout",                     "3 series de 10 reps"),
        ("Planchas laterales",                   "3 series de 45 seg por lado"),
    ],
    "🔵 DÍA 3: Posterior — Glúteo + Isquios + Zona Media": [
        ("Peso muerto rumano con barra",         "4 series de 8 reps (cadera atrás, barra pegada a la pierna — isquios + glúteo)"),
        ("Hip thrust pesado",                    "4 series de 6 reps (pausa 1 seg arriba, sube peso cada semana — glúteo máximo)"),
        ("Sentadilla búlgara con mancuernas",    "4 series de 8 reps por lado (glúteo + cuádriceps)"),
        ("Nordic curl (excéntrico)",             "3 series de 6-8 reps (isquiotibiales, muy potente y efectivo — asistido si hace falta)"),
        ("Leg curl acostado en máquina",         "3 series de 12 reps (bajada 4 seg — isquiotibiales)"),
        ("Cable pull-through",                   "4 series de 12 reps (glúteo + isquio en longitud máxima — cadera atrás, no doblar la espalda)"),
        ("Hip thrust unilateral",                "3 series de 10 reps por lado (glúteo unilateral)"),
        ("Zancada lateral con mancuernas",       "3 series de 10 reps por lado (glúteo medio + aductores)"),
        ("Aducción en máquina",                  "3 series de 15 reps (aductores)"),
        ("Copenhagen plank",                     "3 series de 30 seg por lado (aductores + core) [sin foto disponible por ahora]"),
        ("Pallof press (anti-rotación)",         "3 series de 12 reps por lado (core)"),
    ],
    "🟠 DÍA 4: Tracción — Espalda + Bíceps + Core": [
        ("Dominadas asistidas",                  "4 series al fallo técnico (lastradas si podés en vez de asistidas)"),
        ("Remo en máquina inclinada",            "4 series de 10 reps (apoyo en pecho, espalda media)"),
        ("Polea alta / Jalón al pecho",          "4 series de 10 reps"),
        ("Remo sentado en máquina",              "3 series de 10 reps"),
        ("Pull over en polea",                   "3 series de 12 reps"),
        ("Curl en barra Z",                      "4 series de 10 reps"),
        ("Curl martillo",                        "3 series de 10 reps"),
        ("Curl inverso en polea baja (protección de codo)", "3 series de 12 reps (agarre prono fijo, SIN girar la muñeca — fortalece extensores del codo)"),
        ("Crunch en polea alta",                 "3 series de 15 reps"),
        ("Cable woodchop",                       "3 series de 12 reps por lado (anti-rotación + fuerza core)"),
    ],
    "🔴 DÍA 5: Fuerza Global — Pierna Pesada + Core Intenso": [
        ("Peso muerto convencional con barra",   "5 series de 5 reps (técnica prioritaria, cadena posterior completa — reemplaza al sumo)"),
        ("Sentadilla goblet pesada con mancuerna", "4 series de 8 reps (cuádriceps + glúteo, controlado — reemplaza al hack)"),
        ("Zancada caminando con mancuernas",     "3 series de 12 pasos por lado"),
        ("Prensa de piernas (finisher)",         "2 series de 6 reps con máximo peso posible"),
        ("Gemelos de pie con barra",             "4 series de 15 reps"),
        ("Elevación de rodillas colgado",        "4 series de 12 reps"),
        ("Ab wheel rollout",                     "3 series de 10 reps"),
        ("Plancha lastrada",                     "3 series de 45 seg"),
        ("Russian twist con disco",              "3 series de 20 reps (10 por lado)"),
    ],
}

# ── HISTORIAL ─────────────────────────────────────────────────────────────────
HISTORIAL_PATH = pathlib.Path(__file__).parent / "historial.json"

def cargar_historial():
    if HISTORIAL_PATH.exists():
        with open(HISTORIAL_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def guardar_sesion(sesion_dict):
    hist = cargar_historial()
    hist.append(sesion_dict)
    with open(HISTORIAL_PATH, "w", encoding="utf-8") as f:
        json.dump(hist, f, ensure_ascii=False, indent=2)

# ── SESSION STATE (notas/pesos persisten al cambiar de día) ───────────────────
for _dia, _lista in rutina_detalle.items():
    for _nombre, _ in _lista:
        for _sfx, _val in [("check", False), ("peso", ""), ("dolor", "0 - Sin dolor"), ("notas", "")]:
            _k = f"{_sfx}_{_nombre}"
            if _k not in st.session_state:
                st.session_state[_k] = _val

# ── SCORING ───────────────────────────────────────────────────────────────────
def calcular_score(dia):
    lista = rutina_detalle[dia]
    total = len(lista)
    completados = sum(1 for n, _ in lista if st.session_state.get(f"check_{n}", False))
    if total == 0 or completados == 0:
        return 0, completados, total
    base = (completados / total) * 100
    penalty = 0
    todos_con_peso = True
    for nombre, _ in lista:
        if not st.session_state.get(f"check_{nombre}", False):
            continue
        dolor = st.session_state.get(f"dolor_{nombre}", "0 - Sin dolor")
        if "3 - Fuerte" in dolor:
            penalty += 10
        elif "2 - Moderado" in dolor:
            penalty += 5
        if not st.session_state.get(f"peso_{nombre}", "").strip():
            todos_con_peso = False
    bonus = 5 if todos_con_peso else 0
    return max(0, min(105, round(base - penalty + bonus))), completados, total

# ── SIDEBAR ───────────────────────────────────────────────────────────────────
st.sidebar.warning(
    "💎 **Protocolo Oro Final:**\n"
    "- 2×30 seg TKE con banda (cada pierna)\n"
    "- 2×30 seg sentadilla isométrica\n"
    "- 2×30 seg plancha"
)
st.sidebar.subheader("⏱️ Cronómetro Descanso")
segundos = st.sidebar.number_input("Segundos:", value=60, min_value=1, step=5)
if st.sidebar.button("▶ Iniciar descanso"):
    timer_ph = st.sidebar.empty()
    for restante in range(int(segundos), 0, -1):
        color = "🟢" if restante > 10 else "🔴"
        timer_ph.markdown(f"## {color} {restante} seg")
        time.sleep(1)
    timer_ph.success("🔔 ¡A darle!")

# ── NAVEGACIÓN ────────────────────────────────────────────────────────────────
st.markdown("### 💪 Rutina Barbie")
pagina = st.radio(
    "",
    ["💪 Entrena", "📅 Almanaque", "📊 Stats"],
    horizontal=True,
    label_visibility="collapsed",
    key="nav_pagina",
)

# ─────────────────────────────────────────────────────────────────────────────
# PÁGINA: ENTRENAMIENTO
# ─────────────────────────────────────────────────────────────────────────────
if pagina == "💪 Entrena":
    dia_actual = st.selectbox("📅 ¿Qué toca hoy?", list(rutina_detalle.keys()))

    score, completados, total = calcular_score(dia_actual)
    st.progress(completados / total if total else 0)
    st.markdown(
        f"<p class='progress-label'>{completados}/{total} ejercicios completados · "
        f"Puntaje estimado: <b>{score} pts</b></p>",
        unsafe_allow_html=True,
    )

    for ejercicio, objetivo in rutina_detalle[dia_actual]:
        with st.expander(f"🔹 {ejercicio}"):
            st.info(f"🎯 {objetivo}")
            url_foto = fotos_ejercicios.get(ejercicio, "")
            if url_foto:
                st.image(url_foto, use_container_width=True)
            st.checkbox("✅ Completado", key=f"check_{ejercicio}")
            st.text_input("🏋️ Peso/Carga", key=f"peso_{ejercicio}", placeholder="Ej: 30 kg")
            st.select_slider(
                "😣 Dolor",
                options=["0 - Sin dolor", "1 - Leve", "2 - Moderado", "3 - Fuerte"],
                key=f"dolor_{ejercicio}",
            )
            st.text_area("📝 Notas", key=f"notas_{ejercicio}", height=80)

    st.divider()

    if st.button("✅ Finalizar Sesión", use_container_width=True):
        ejercicios_data = [
            {
                "nombre": nombre,
                "completado": st.session_state.get(f"check_{nombre}", False),
                "carga": st.session_state.get(f"peso_{nombre}", ""),
                "dolor": st.session_state.get(f"dolor_{nombre}", "0 - Sin dolor"),
                "notas": st.session_state.get(f"notas_{nombre}", ""),
            }
            for nombre, _ in rutina_detalle[dia_actual]
        ]
        score_f, comp_f, total_f = calcular_score(dia_actual)
        guardar_sesion({
            "fecha": str(date.today()),
            "dia": dia_actual,
            "puntaje": score_f,
            "completados": comp_f,
            "total": total_f,
            "ejercicios": ejercicios_data,
        })

        emoji_s = "🔥" if score_f > 90 else "💪" if score_f > 70 else "👍" if score_f > 50 else "😅"
        st.balloons()
        st.markdown(f"<div class='score-big'>{emoji_s} {score_f} pts</div>", unsafe_allow_html=True)
        st.success(f"¡Sesión guardada! {comp_f}/{total_f} ejercicios completados.")

        df_csv = pd.DataFrame([{
            "Fecha": str(date.today()),
            "Ejercicio": e["nombre"],
            "Completado": "Sí" if e["completado"] else "No",
            "Carga": e["carga"],
            "Dolor": e["dolor"],
            "Notas": e["notas"],
        } for e in ejercicios_data])
        st.download_button(
            "📥 Descargar sesión (CSV)",
            data=df_csv.to_csv(index=False).encode("utf-8"),
            file_name=f"gym_{date.today()}.csv",
            mime="text/csv",
            use_container_width=True,
        )

# ─────────────────────────────────────────────────────────────────────────────
# PÁGINA: ALMANAQUE
# ─────────────────────────────────────────────────────────────────────────────
elif pagina == "📅 Almanaque":
    historial = cargar_historial()
    hoy = date.today()
    year, month = hoy.year, hoy.month

    DIA_CSS = {"DÍA 1": "d1", "DÍA 2": "d2", "DÍA 3": "d3", "DÍA 4": "d4", "DÍA 5": "d5"}
    fechas_sesion = {}
    for s in historial:
        dia_str = s.get("dia", "")
        for key, css in DIA_CSS.items():
            if key in dia_str:
                fechas_sesion[s.get("fecha", "")] = css
                break

    MESES_ES = {
        1: "Enero", 2: "Febrero", 3: "Marzo", 4: "Abril",
        5: "Mayo", 6: "Junio", 7: "Julio", 8: "Agosto",
        9: "Septiembre", 10: "Octubre", 11: "Noviembre", 12: "Diciembre",
    }
    sesiones_mes = sum(1 for f in fechas_sesion if f.startswith(f"{year}-{month:02d}"))
    st.markdown(f"### {MESES_ES[month]} {year} — **{sesiones_mes}** días entrenados 💪")

    cal_html = """
    <style>
    .cal-wrap { max-width: 360px; margin: 0 auto; }
    .cal-grid { display: grid; grid-template-columns: repeat(7, 1fr); gap: 5px; text-align: center; }
    .cal-hdr { font-size: 12px; color: #777; padding: 4px 0; font-weight: 700; }
    .cal-cell { width: 38px; height: 38px; line-height: 38px; border-radius: 50%;
                font-size: 14px; margin: auto; cursor: default; }
    .cal-empty { background: transparent; }
    .cal-normal { background: #2a2a2a; color: #aaa; }
    .cal-d1 { background: #1a4731; color: #69d99e; font-weight: 700; }
    .cal-d2 { background: #4a3500; color: #ffc542; font-weight: 700; }
    .cal-d3 { background: #0d2d4d; color: #5eb8ff; font-weight: 700; }
    .cal-d4 { background: #4a2a00; color: #ffab40; font-weight: 700; }
    .cal-d5 { background: #4a0d0d; color: #ff6b6b; font-weight: 700; }
    .cal-today { outline: 2px solid #ff4b4b; outline-offset: 2px; }
    </style>
    <div class="cal-wrap"><div class="cal-grid">
    <div class="cal-hdr">Lun</div><div class="cal-hdr">Mar</div><div class="cal-hdr">Mié</div>
    <div class="cal-hdr">Jue</div><div class="cal-hdr">Vie</div><div class="cal-hdr">Sáb</div>
    <div class="cal-hdr">Dom</div>
    """
    for week in cal_module.monthcalendar(year, month):
        for d in week:
            if d == 0:
                cal_html += '<div class="cal-cell cal-empty"></div>'
            else:
                fecha_str = f"{year}-{month:02d}-{d:02d}"
                css_extra = fechas_sesion.get(fecha_str, "normal")
                today_cls = " cal-today" if d == hoy.day else ""
                cal_html += f'<div class="cal-cell cal-{css_extra}{today_cls}">{d}</div>'
    cal_html += "</div></div>"
    st.markdown(cal_html, unsafe_allow_html=True)

    st.markdown("""
    <div style="margin-top:20px; font-size:14px; line-height:2.2;">
    <span style="background:#1a4731;color:#69d99e;padding:3px 10px;border-radius:8px;font-weight:700;">D1</span>
    &nbsp;Cuádriceps + Rodilla &nbsp;&nbsp;
    <span style="background:#4a3500;color:#ffc542;padding:3px 10px;border-radius:8px;font-weight:700;">D2</span>
    &nbsp;Empuje<br>
    <span style="background:#0d2d4d;color:#5eb8ff;padding:3px 10px;border-radius:8px;font-weight:700;">D3</span>
    &nbsp;Posterior (Glúteo) &nbsp;&nbsp;
    <span style="background:#4a2a00;color:#ffab40;padding:3px 10px;border-radius:8px;font-weight:700;">D4</span>
    &nbsp;Tracción<br>
    <span style="background:#4a0d0d;color:#ff6b6b;padding:3px 10px;border-radius:8px;font-weight:700;">D5</span>
    &nbsp;Fuerza Global (Pierna)
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# PÁGINA: ESTADÍSTICAS
# ─────────────────────────────────────────────────────────────────────────────
elif pagina == "📊 Stats":
    historial = cargar_historial()

    if not historial:
        st.info("Todavía no hay sesiones guardadas. ¡Completá tu primer entrenamiento!")
    else:
        scores = [s.get("puntaje", 0) for s in historial]
        col1, col2, col3 = st.columns(3)
        col1.metric("Total sesiones", len(historial))
        col2.metric("Puntaje promedio", round(sum(scores) / len(scores)))
        col3.metric("Mejor puntaje", max(scores))

        if len(scores) > 1:
            st.subheader("Evolución del puntaje")
            df_scores = pd.DataFrame(
                {"Puntaje": scores},
                index=[s["fecha"] for s in historial],
            )
            st.line_chart(df_scores)

        rows = []
        for s in historial:
            for ej in s.get("ejercicios", []):
                rows.append({
                    "Fecha": s.get("fecha", ""),
                    "Día": s.get("dia", ""),
                    "Ejercicio": ej.get("nombre", ""),
                    "Completado": "Sí" if ej.get("completado") else "No",
                    "Carga": ej.get("carga", ""),
                    "Dolor": ej.get("dolor", ""),
                    "Notas": ej.get("notas", ""),
                })
        df_all = pd.DataFrame(rows)

        st.subheader("Historial completo")
        opciones = ["Todos"] + sorted(df_all["Ejercicio"].unique().tolist())
        filtro = st.selectbox("Filtrar por ejercicio", opciones, key="filtro_ejercicio")
        df_show = df_all if filtro == "Todos" else df_all[df_all["Ejercicio"] == filtro]
        st.dataframe(df_show, use_container_width=True, hide_index=True)

        st.download_button(
            "📥 Descargar historial completo (CSV)",
            data=df_all.to_csv(index=False).encode("utf-8"),
            file_name="historial_gym.csv",
            mime="text/csv",
            use_container_width=True,
        )

        df_comp = df_all[df_all["Completado"] == "Sí"].copy()
        if not df_comp.empty:
            def nivel_dolor(d):
                s = str(d)
                if "3" in s: return 3
                if "2" in s: return 2
                if "1" in s: return 1
                return 0
            df_comp["dolor_num"] = df_comp["Dolor"].apply(nivel_dolor)
            top_dolor = df_comp.groupby("Ejercicio")["dolor_num"].mean().sort_values(ascending=False).head(10)
            if top_dolor.max() > 0:
                st.subheader("🩺 Dolor promedio por ejercicio (top 10)")
                st.bar_chart(top_dolor)

# ── NGROK ─────────────────────────────────────────────────────────────────────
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
