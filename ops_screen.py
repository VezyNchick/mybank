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

    def row(letter, bg, title, sub, amount, is_plus=False, note=None, ts=None, date_label="Сегодня", custom_avatar=None):
        return make_op_row(data, lambda: root_holder[0], notify, letter, bg, title, sub, amount, is_plus, note, ts, date_label, custom_avatar)

    def build_history():
        rows = []
        hist = data.get("custom_history", [])
        if hist:
            rows.append(ft.Text("Недавние операции", size=18, weight=ft.FontWeight.BOLD))
            for h in hist:
                rows.append(row("Р", ft.Colors.AMBER_400, h["title"], "Переводы", h["amount"], h["is_plus"], ts=h.get("ts")))
        else:
            rows.append(
                ft.Container(
                    padding=ft.padding.symmetric(vertical=40),
                    alignment=ft.alignment.center,
                    content=ft.Column([
                        ft.Icon(ft.Icons.RECEIPT_LONG_OUTLINED, size=44, color=ft.Colors.GREY_600),
                        ft.Text("Операций пока нет", size=16, weight=ft.FontWeight.W_500, color=ft.Colors.GREY_400),
                        ft.Text("Совершите перевод или пополнение,\nчтобы они появились здесь", size=12, color=ft.Colors.GREY_500, text_align=ft.TextAlign.CENTER),
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6),
                )
            )
        return rows

    def render_content():
        body_col.controls.clear()
        hist = data.get("custom_history", [])
        spent_num = sum(h.get("val", 0) for h in hist if not h.get("is_plus"))
        income_num = sum(h.get("val", 0) for h in hist if h.get("is_plus"))

        spent_val = f"{int(round(spent_num)):,} ₽".replace(",", " ")
        income_val = f"{int(round(income_num)):,} ₽".replace(",", " ")

        if state["mode"] == "all":
            summary = ft.Row([
                ft.Column([
                    ft.Container(bgcolor="#1E1E1E", padding=14, border_radius=16, width=170, ink=True, on_click=lambda e: set_mode("spent"), content=ft.Column([ft.Text(spent_val, size=17, weight=ft.FontWeight.BOLD), ft.Text("Траты", size=12, color=ft.Colors.GREY_400)], spacing=2)),
                    ft.Container(bgcolor="#1E1E1E", padding=14, border_radius=16, width=170, ink=True, on_click=lambda e: set_mode("income"), content=ft.Column([ft.Text(income_val, size=17, weight=ft.FontWeight.BOLD), ft.Text("Доходы", size=12, color=ft.Colors.GREY_400)], spacing=2)),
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
