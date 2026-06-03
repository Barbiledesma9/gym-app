import asyncio
import csv
import io
from datetime import date

import flet as ft

# ── DATOS ──────────────────────────────────────────────────────────────────────

fotos_ejercicios = {
    # DÍA 1 — Rodilla + Glúteos
    "Terminal Knee Extension (TKE)": "https://i.ytimg.com/vi/lUFXZJHE8hM/maxresdefault.jpg",
    "Sentadilla española (Spanish squat)": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRJX3MGggO1NXpq7uwaqixj2oYQpdBsprwxfA&s",
    "Prensa de pierna unilateral": "https://static.strengthlevel.com/images/exercises/single-leg-press/single-leg-press-800.jpg",
    "Leg curl sentado en máquina": "https://static.strengthlevel.com/images/exercises/seated-leg-curl/seated-leg-curl-800.jpg",
    "Tibial anterior en pared": "https://fisiolution.com/wp-content/uploads/2024/09/FOTO-6-MARTA-OK-PERIOTITIS-750x266.jpg",
    "Prensa de gemelos (leg press)": "https://static.strengthlevel.com/images/exercises/calf-press-on-leg-press/calf-press-on-leg-press-800.jpg",
    "Hip thrust pesado": "https://static.strengthlevel.com/images/exercises/hip-thrust/hip-thrust-800.jpg",
    "Abducción en máquina": "https://eresfitness.com/wp-content/uploads/36111105-Lever-Seated-Hip-Abduction-female_Hips_max.webp",
    "Polea alta / Jalón al pecho": "https://eresfitness.com/wp-content/uploads/2019/05/Jalón-o-Polea-al-pecho-Músculos-involucrados.jpg.webp",
    "Cable woodchop": "https://static.strengthlevel.com/images/exercises/cable-woodchop/cable-woodchop-800.jpg",
    "Crunch en máquina": "https://static.strengthlevel.com/images/exercises/machine-crunch/machine-crunch-800.jpg",

    # DÍA 2 — Codo + Pecho + Hombros
    "Curl en polea baja": "https://static.strengthlevel.com/images/exercises/cable-curl/cable-curl-800.jpg",
    "Pushdown en polea (tríceps)": "https://static.strengthlevel.com/images/exercises/tricep-pushdown/tricep-pushdown-800.jpg",
    "Pronosupinación antebrazo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTp--6JCdbo4h6lyvbGmykoSMvxxCHFni_Lig&s",
    "Flexión y extensión de muñeca": "https://centrorubiovalor.es/wp-content/uploads/2015/01/dibu-1-manos-dentro-del-texto-peque%C3%B1o-copia2.jpg",
    "Face pull": "https://weighttraining.guide/wp-content/uploads/2016/10/Face-pull-resized.png",
    "Rear delt fly en máquina": "https://static.strengthlevel.com/images/exercises/machine-reverse-fly/machine-reverse-fly-800.jpg",
    "Press inclinado en máquina": "https://static.strengthlevel.com/images/exercises/incline-machine-press/incline-machine-press-800.jpg",
    "Press militar en máquina": "https://static.strengthlevel.com/images/exercises/machine-shoulder-press/machine-shoulder-press-800.jpg",
    "Vuelos laterales en máquina": "https://static.strengthlevel.com/images/exercises/machine-lateral-raise/machine-lateral-raise-800.jpg",
    "Aperturas en máquina (Chest Fly)": "https://static.strengthlevel.com/images/exercises/pec-deck-fly/pec-deck-fly-800.jpg",
    "Planchas laterales": "https://mdurance.com/wp-content/uploads/2025/04/imag-ejer1_plancha-lateral.png",
    "Ab wheel rollout": "https://i.ytimg.com/vi/tCeBeVQ_YP8/maxresdefault.jpg",

    # DÍA 3 — Cadena Posterior
    "Sumo deadlift": "https://static.strengthlevel.com/images/exercises/sumo-deadlift/sumo-deadlift-800.jpg",
    "Sentadilla búlgara": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRZAjNBJ4hpKfzla4522aAH56JNnT3VYAQeeA&s",
    "Peso muerto rumano": "https://cdn.shopify.com/s/files/1/0425/7667/4983/files/2_c9560585-c10c-48ec-a77a-d07a5d1bb3a4.png?v=1706627009",
    "Leg curl acostado en máquina": "https://static.strengthlevel.com/images/exercises/lying-leg-curl/lying-leg-curl-800.jpg",
    "Cable kickback (glúteo)": "https://i.ytimg.com/vi/Ex8oMgmGXMk/maxresdefault.jpg",
    "Extensión cadera polea": "https://i.pinimg.com/736x/30/7d/5a/307d5a6b1de902a32c654ff5b35522d9.jpg",
    "Aducción en máquina": "https://eresfitness.com/wp-content/uploads/36121105-Lever-Seated-Hip-Adduction-female_Thighs_max.webp",
    "Dominadas asistidas": "https://eresfitness.com/wp-content/uploads/2020/02/25291105-Assisted-Pull-up-female_Back_max.png",
    "Pull over en polea": "https://www.gladiatorfit.ch/wp-content/uploads/2023/01/pull-over-poulie-1000x563.jpg",
    "Copenhagen plank": "https://i.ytimg.com/vi/lLqGVP5oUQQ/maxresdefault.jpg",
    "Cable pull-through": "https://static.strengthlevel.com/images/exercises/cable-pull-through/cable-pull-through-800.jpg",

    # DÍA 4 — Fuerza Global
    "Hack squat en máquina": "https://eresfitness.com/wp-content/uploads/2020/12/07411105-Sled-Closer-Hack-Squat_Thighs_max.png",
    "Reverse Nordic (cuádriceps)": "https://i.ytimg.com/vi/bUbW_b2NYUE/maxresdefault.jpg",
    "Hip thrust unilateral": "https://i.ytimg.com/vi/V7IM2-uG0nw/maxresdefault.jpg",
    "Gemelos en máquina sentado": "https://static.strengthlevel.com/images/exercises/seated-calf-raise/seated-calf-raise-800.jpg",
    "Curl en barra Z": "https://static.strengthlevel.com/images/exercises/ez-bar-curl/ez-bar-curl-800.jpg",
    "Extensión tríceps en máquina": "https://static.strengthlevel.com/images/exercises/tricep-extension/tricep-extension-800.jpg",
    "Press pecho en máquina": "https://static.strengthlevel.com/images/exercises/machine-chest-press/machine-chest-press-800.jpg",
    "Remo sentado en máquina": "https://static.strengthlevel.com/images/exercises/seated-cable-row/seated-cable-row-800.jpg",
    "Curl martillo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQe08VAEKd6u1OnVw8PKyActfm9V0QM3Z2qzQ&s",
    "Prensa de piernas (finisher)": "https://static.strengthlevel.com/images/exercises/leg-press/leg-press-800.jpg",
    "Plancha lastrada": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQKR2siQYtdyn8aiRAoyqnbRonvSXJZt_mH9A&s",
}

rutina_detalle = {
    "🟢 DÍA 1: Rodilla + Glúteos": [
        ("Terminal Knee Extension (TKE)",       "3 series de 15 reps con banda (activación VMO — hacer SIEMPRE primero)"),
        ("Sentadilla española (Spanish squat)",  "3 series de 45 seg (Isométrico)"),
        ("Prensa de pierna unilateral",          "4 series de 10 reps por lado (pies BAJOS y juntos = VMO/cuádriceps; pies ALTOS y separados = glúteos — alternar según objetivo del día)"),
        ("Leg curl sentado en máquina",          "3 series de 12 reps (bajada 4 seg — fase excéntrica clave para rodilla)"),
        ("Tibial anterior en pared",             "3 series de 15 reps"),
        ("Prensa de gemelos (leg press)",        "4 series de 15 reps"),
        ("Hip thrust pesado",                    "4 series de 8 reps"),
        ("Abducción en máquina",                 "3 series de 15 reps"),
        ("Polea alta / Jalón al pecho",          "3 series de 12 reps"),
        ("Cable woodchop",                        "3 series de 12 reps por lado (anti-rotación + fuerza core)"),
        ("Crunch en máquina",                    "3 series de 15 reps"),
    ],
    "🟡 DÍA 2: Codo + Pecho + Hombros": [
        ("Curl en polea baja",                   "4 series de 12 reps"),
        ("Pushdown en polea (tríceps)",           "4 series de 12 reps"),
        ("Pronosupinación antebrazo",             "3 series de 15 reps"),
        ("Flexión y extensión de muñeca",        "3 series de 15 reps"),
        ("Face pull",                             "3 series de 15 reps"),
        ("Rear delt fly en máquina",              "4 series de 12 reps (deltoides posterior — sube peso cada semana)"),
        ("Press inclinado en máquina",           "4 series de 8-10 reps"),
        ("Press militar en máquina",             "4 series de 10 reps"),
        ("Vuelos laterales en máquina",          "3 series de 15 reps"),
        ("Aperturas en máquina (Chest Fly)",     "3 series de 12 reps"),
        ("Planchas laterales",                   "3 series de 45 seg por lado"),
        ("Ab wheel rollout",                     "3 series de 10 reps"),
    ],
    "🔵 DÍA 3: Cadena Posterior": [
        ("Sumo deadlift",                        "4 series de 8 reps"),
        ("Sentadilla búlgara",                   "4 series de 8 reps por lado"),
        ("Peso muerto rumano",                   "4 series de 10 reps"),
        ("Leg curl acostado en máquina",         "3 series de 12 reps (bajada 4 seg — fase excéntrica clave para rodilla)"),
        ("Cable kickback (glúteo)",              "3 series de 15 reps por lado"),
        ("Extensión cadera polea",               "3 series de 15 reps"),
        ("Aducción en máquina",                  "3 series de 15 reps"),
        ("Dominadas asistidas",                  "3 series al fallo técnico"),
        ("Pull over en polea",                   "3 series de 12 reps"),
        ("Copenhagen plank",                     "3 series de 30 seg por lado"),
        ("Cable pull-through",                    "4 series de 12 reps (glúteo + isquio en longitud máxima — cadera atrás, no doblar la espalda)"),
    ],
    "🔴 DÍA 4: Fuerza Global": [
        ("Hack squat en máquina",                "4 series de 8 reps (rodillas rastrean sobre los pies siempre — pies más altos = menos estrés patelofemoral)"),
        ("Reverse Nordic (cuádriceps)",          "3 series de 8 reps (controlado, sin rebote)"),
        ("Hip thrust unilateral",                "3 series de 10 reps por lado"),
        ("Gemelos en máquina sentado",           "4 series de 15 reps"),
        ("Curl en barra Z",                      "4 series de 10 reps"),
        ("Extensión tríceps en máquina",         "4 series de 12 reps"),
        ("Press pecho en máquina",               "4 series de 8 reps"),
        ("Remo sentado en máquina",              "4 series de 10 reps"),
        ("Curl martillo",                        "3 series de 10 reps"),
        ("Prensa de piernas (finisher)",          "2 series de 6 reps con máximo peso posible"),
        ("Plancha lastrada",                     "3 series de 45 seg"),
    ],
}

# ── APP ────────────────────────────────────────────────────────────────────────

def main(page: ft.Page):
    page.title = "Gym Superador Pro v2"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0f0f1a"
    page.scroll = ft.ScrollMode.AUTO
    page.padding = 12

    exercise_controls = []
    csv_ref = [""]

    def show_snack(msg, color=ft.colors.BLUE_700):
        page.snack_bar = ft.SnackBar(
            ft.Text(msg, color=ft.colors.WHITE),
            bgcolor=color,
            duration=3000,
        )
        page.snack_bar.open = True
        page.update()

    def on_save(e: ft.FilePickerResultEvent):
        if e.path:
            with open(e.path, "w", encoding="utf-8", newline="") as f:
                f.write(csv_ref[0])
            show_snack("Sesion guardada correctamente", ft.colors.GREEN_600)

    file_picker = ft.FilePicker(on_result=on_save)
    page.overlay.append(file_picker)

    # ── Cronómetro ──
    timer_running = [False]
    timer_display = ft.Text(
        "60",
        size=52,
        weight=ft.FontWeight.BOLD,
        color=ft.colors.GREEN_400,
        text_align=ft.TextAlign.CENTER,
    )
    timer_input = ft.TextField(
        label="Segundos",
        value="60",
        width=110,
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.CENTER,
        dense=True,
    )

    async def countdown():
        timer_running[0] = True
        secs = int(timer_input.value or "60")
        while secs > 0 and timer_running[0]:
            timer_display.value = str(secs)
            timer_display.color = ft.colors.GREEN_400 if secs > 10 else ft.colors.RED_400
            page.update()
            await asyncio.sleep(1)
            secs -= 1
        if timer_running[0]:
            timer_display.value = "Listo!"
            timer_display.color = ft.colors.AMBER_400
        timer_running[0] = False
        page.update()

    def start_timer(e):
        if not timer_running[0]:
            page.run_task(countdown)

    def reset_timer(e):
        timer_running[0] = False
        timer_display.value = timer_input.value or "60"
        timer_display.color = ft.colors.GREEN_400
        page.update()

    timer_card = ft.Container(
        bgcolor="#16213e",
        border_radius=14,
        padding=16,
        margin=ft.margin.only(top=8),
        content=ft.Column(
            [
                ft.Text("Cronometro de Descanso", size=15, weight=ft.FontWeight.BOLD),
                timer_display,
                timer_input,
                ft.Row(
                    [
                        ft.ElevatedButton(
                            "Iniciar",
                            on_click=start_timer,
                            bgcolor=ft.colors.GREEN_700,
                            color=ft.colors.WHITE,
                            expand=True,
                        ),
                        ft.ElevatedButton(
                            "Reset",
                            on_click=reset_timer,
                            bgcolor=ft.colors.GREY_700,
                            color=ft.colors.WHITE,
                            expand=True,
                        ),
                    ]
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=8,
        ),
    )

    protocolo_card = ft.Container(
        bgcolor="#1a0d00",
        border_radius=14,
        padding=14,
        margin=ft.margin.only(top=8),
        border=ft.border.all(1, ft.colors.AMBER_700),
        content=ft.Column(
            [
                ft.Text(
                    "Protocolo Oro Final",
                    size=14,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.AMBER_300,
                ),
                ft.Text("2x30 seg TKE con banda (cada pierna)", size=12),
                ft.Text("2x30 seg sentadilla isometrica", size=12),
                ft.Text("2x30 seg plancha", size=12),
            ],
            spacing=4,
        ),
    )

    # ── Tarjeta de ejercicio ──
    def build_tile(ejercicio, objetivo):
        check = ft.Checkbox(label="Completado", fill_color=ft.colors.GREEN_600)
        peso = ft.TextField(
            label="Peso / Carga",
            hint_text="Ej: 30 kg",
            expand=True,
            dense=True,
        )
        dolor = ft.Dropdown(
            label="Dolor",
            options=[
                ft.dropdown.Option("0", "0 - Sin dolor"),
                ft.dropdown.Option("1", "1 - Leve"),
                ft.dropdown.Option("2", "2 - Moderado"),
                ft.dropdown.Option("3", "3 - Fuerte"),
            ],
            value="0",
            width=155,
            dense=True,
        )
        notas = ft.TextField(
            label="Notas",
            multiline=True,
            min_lines=2,
            max_lines=4,
            expand=True,
        )
        img_box = ft.Container(visible=False, border_radius=10, clip_behavior=ft.ClipBehavior.HARD_EDGE)

        def toggle_img(e, ej=ejercicio):
            url = fotos_ejercicios.get(ej)
            if not url:
                return
            if img_box.visible:
                img_box.visible = False
            else:
                img_box.content = ft.Image(src=url, fit=ft.ImageFit.CONTAIN, border_radius=10)
                img_box.visible = True
            page.update()

        tile = ft.ExpansionTile(
            title=ft.Text(ejercicio, size=13, weight=ft.FontWeight.W_600),
            subtitle=ft.Text(objetivo, size=11, color=ft.colors.BLUE_300, italic=True),
            controls=[
                ft.Container(
                    padding=ft.padding.only(left=12, right=12, bottom=14),
                    content=ft.Column(
                        [
                            ft.Container(
                                bgcolor="#0d3b66",
                                border_radius=8,
                                padding=ft.padding.symmetric(horizontal=12, vertical=8),
                                content=ft.Text(
                                    f"Objetivo: {objetivo}",
                                    size=13,
                                    color=ft.colors.LIGHT_BLUE_200,
                                ),
                            ),
                            check,
                            ft.ElevatedButton(
                                "Ver tecnica",
                                on_click=toggle_img,
                                bgcolor=ft.colors.PURPLE_800,
                                color=ft.colors.WHITE,
                            ),
                            img_box,
                            ft.Row([peso, dolor], spacing=8),
                            notas,
                        ],
                        spacing=8,
                    ),
                )
            ],
        )
        return tile, check, peso, dolor, notas

    exercises_col = ft.Column(tight=True, spacing=2)

    def update_day(e):
        nonlocal exercise_controls
        exercise_controls = []
        exercises_col.controls.clear()
        day = day_selector.value
        if not day:
            page.update()
            return
        for ej, obj in rutina_detalle[day]:
            tile, check, peso, dolor, notas = build_tile(ej, obj)
            exercise_controls.append((ej, check, peso, dolor, notas))
            exercises_col.controls.append(tile)
        page.update()

    day_selector = ft.Dropdown(
        label="Que toca entrenar hoy?",
        options=[ft.dropdown.Option(d) for d in rutina_detalle],
        value=list(rutina_detalle.keys())[0],
        on_change=update_day,
        expand=True,
    )

    def finalizar(e):
        datos = [
            {
                "Fecha": str(date.today()),
                "Ejercicio": ej,
                "Carga": peso.value or "",
                "Nivel Dolor": dolor.value or "0",
                "Notas": notas.value or "",
            }
            for ej, check, peso, dolor, notas in exercise_controls
            if check.value
        ]
        if not datos:
            show_snack("No marcaste ningun ejercicio como completado.", ft.colors.RED_700)
            return
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=["Fecha", "Ejercicio", "Carga", "Nivel Dolor", "Notas"])
        writer.writeheader()
        writer.writerows(datos)
        csv_ref[0] = buf.getvalue()
        file_picker.save_file(
            dialog_title="Guardar sesion",
            file_name=f"entrenamiento_{date.today()}.csv",
            allowed_extensions=["csv"],
        )

    page.add(
        ft.Container(
            content=ft.Text(
                "Gym Superador Pro v2",
                size=22,
                weight=ft.FontWeight.BOLD,
                text_align=ft.TextAlign.CENTER,
                color=ft.colors.WHITE,
            ),
            alignment=ft.alignment.center,
            padding=ft.padding.only(bottom=6),
        ),
        day_selector,
        ft.Divider(color=ft.colors.GREY_800, height=16),
        exercises_col,
        ft.Divider(color=ft.colors.GREY_800, height=16),
        timer_card,
        protocolo_card,
        ft.Container(height=10),
        ft.ElevatedButton(
            "Finalizar Sesion",
            on_click=finalizar,
            bgcolor=ft.colors.GREEN_600,
            color=ft.colors.WHITE,
            width=float("inf"),
            height=52,
        ),
        ft.Container(height=20),
    )

    update_day(None)


ft.app(main)
