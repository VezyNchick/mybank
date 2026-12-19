import flet as ft
from ops_helpers import clear_recent_ops_helper, make_op_row
from ops_analytics_view import build_analytics_section

def build_ops_view(data, on_back, notify):
    state = {"mode": "all"}
    body_col = ft.Column(spacing=12)
    root_holder = [None]

    gear_btn = ft.IconButton(ft.Icons.SETTINGS_OUTLINED, icon_color=ft.Colors.BLUE_300, visible=False, on_click=lambda e: notify("Настройки аналитики"))

    def set_mode(m):
        state["mode"] = m
        gear_btn.visible = (m != "all")
        render_content()
        root_holder[0].update()

    def handle_back(e):
        if state["mode"] != "all":
            set_mode("all")
        else:
            on_back()

    def on_clear(e):
        clear_recent_ops_helper(data, lambda: (render_content(), body_col.update()))

    def row(letter, bg, title, sub, amount, is_plus=False, note=None, ts=None, date_label="Сегодня, 13:13", custom_avatar=None):
        return make_op_row(data, lambda: root_holder[0], notify, letter, bg, title, sub, amount, is_plus, note, ts, date_label, custom_avatar)

    def build_history():
        rows = []
        for h in data.get("custom_history", []):
            rows.append(row("Р", ft.Colors.AMBER_400, h["title"], "Переводы", h["amount"], h["is_plus"], ts=h.get("ts")))

        rows.extend([
            ft.Row([ft.Text("Сегодня", size=18, weight=ft.FontWeight.BOLD), ft.Text("-500 ₽", size=14, color=ft.Colors.GREY_400)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            row("Р", ft.Colors.AMBER_400, "Снятие в банкомате", "Наличные", "-500 ₽", False, date_label="Сегодня, 11:20"),
            ft.Row([ft.Text("Вчера", size=18, weight=ft.FontWeight.BOLD), ft.Text("+36 ₽", size=14, color=ft.Colors.GREY_400)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            row("А", "#DC2626", "Марианна Б.", "Переводы", "+36 ₽", True, "Перевод денежных средств", date_label="17 декабря, 19:45"),
            ft.Row([ft.Text("15 декабря", size=18, weight=ft.FontWeight.BOLD), ft.Text("+100 ₽", size=14, color=ft.Colors.GREY_400)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            row("Р", ft.Colors.AMBER_400, "Виктория М.", "Переводы", "+100 ₽", True, date_label="15 декабря, 14:10"),
            ft.Row([ft.Text("10 декабря", size=18, weight=ft.FontWeight.BOLD), ft.Text("+100,02 ₽", size=14, color=ft.Colors.GREY_400)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            row("С", "#16A34A", "Мадина М.", "Переводы", "+100,02 ₽", True, date_label="10 декабря, 16:32"),
            ft.Row([ft.Text("9 декабря", size=18, weight=ft.FontWeight.BOLD), ft.Text("-2 300 ₽", size=14, color=ft.Colors.GREY_400)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            row("Р", ft.Colors.AMBER_400, "Людмила Р.", "Переводы", "-300 ₽", False, date_label="9 декабря, 12:05"),
        ])
        return rows

    def render_content():
        body_col.controls.clear()
        spent_val = f"{int(round(data.get('spent_month', 4154))):,} ₽".replace(",", " ")

        if state["mode"] == "all":
            summary = ft.Row([
                ft.Column([
                    ft.Container(bgcolor="#1E1E1E", padding=14, border_radius=16, width=170, ink=True, on_click=lambda e: set_mode("spent"), content=ft.Column([ft.Text(spent_val, size=17, weight=ft.FontWeight.BOLD), ft.Text("Траты", size=12, color=ft.Colors.GREY_400)], spacing=2)),
                    ft.Container(bgcolor="#1E1E1E", padding=14, border_radius=16, width=170, ink=True, on_click=lambda e: set_mode("income"), content=ft.Column([ft.Text("6 286 ₽", size=17, weight=ft.FontWeight.BOLD), ft.Text("Доходы", size=12, color=ft.Colors.GREY_400)], spacing=2)),
                ], spacing=10),
                ft.Container(bgcolor="#1E1E1E", padding=14, border_radius=16, expand=True, height=138, ink=True, on_click=lambda e: notify("Аналитика финансов"), content=ft.Column([ft.Text("Аналитика\nфинансов", size=15, weight=ft.FontWeight.BOLD), ft.Text("Подвели итоги года", size=11, color=ft.Colors.GREY_400), ft.Container(expand=True), ft.Row([ft.Icon(ft.Icons.PARK, color=ft.Colors.GREEN_400, size=32)], alignment=ft.MainAxisAlignment.END)], spacing=2)),
            ], spacing=10)
            body_col.controls.extend([summary, *build_history()])
        else:
            body_col.controls.extend(build_analytics_section(data, state["mode"] == "spent", row, notify))

    render_content()

    top_bar = ft.Row([
        ft.IconButton(ft.Icons.ARROW_BACK, icon_color=ft.Colors.BLUE_300, on_click=handle_back),
        ft.Row([ft.GestureDetector(on_tap=on_clear, content=ft.Text("О", size=18, weight=ft.FontWeight.BOLD)), ft.Text("перации", size=18, weight=ft.FontWeight.BOLD)], spacing=0),
        ft.Container(expand=True),
        ft.IconButton(ft.Icons.SEARCH, icon_color=ft.Colors.BLUE_300, on_click=lambda e: notify("Поиск операций")),
        gear_btn,
    ], spacing=0)

    filters = ft.Row([ft.Container(bgcolor="#262628", padding=ft.padding.symmetric(horizontal=12, vertical=7), border_radius=16, content=ft.Text(f, size=12)) for f in ["Декабрь ▾", "Категории ▾", "Счета и карты ▾"]], scroll=ft.ScrollMode.AUTO, spacing=8)
    scroll_area = ft.Container(padding=16, expand=True, content=ft.Column([body_col], scroll=ft.ScrollMode.AUTO))

    root_ops = ft.Column([ft.Container(padding=ft.padding.only(left=6, right=8, top=6), content=top_bar), ft.Container(padding=ft.padding.symmetric(horizontal=16), content=filters), scroll_area], expand=True, spacing=6)
    root_holder[0] = root_ops
    return root_ops
