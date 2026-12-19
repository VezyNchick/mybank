import flet as ft

def build_chat_view(page):
    messages = [
        ("В", "Если вы хотите отключить привязку, мы можем помочь с этим.", "21:52", False),
        ("Вы", "Нет спасибо уже всё решил", "21:52", True),
        ("В", "Рад, что вопрос решился. Всего доброго!", "21:52", False),
    ]
    chat_col = ft.Column(spacing=10, scroll=ft.ScrollMode.AUTO, expand=True)

    def render_msgs():
        chat_col.controls.clear()
        for sender, txt, tm, is_me in messages:
            bubble = ft.Container(
                bgcolor="#2563EB" if is_me else "#1E1E1E", padding=12, border_radius=16, width=260,
                content=ft.Column([
                    ft.Text(txt, size=14),
                    ft.Row([ft.Text(tm, size=10, color=ft.Colors.WHITE70)], alignment=ft.MainAxisAlignment.END),
                ], spacing=2),
            )
            chat_col.controls.append(ft.Row([bubble], alignment=ft.MainAxisAlignment.END if is_me else ft.MainAxisAlignment.START))

    msg_input = ft.TextField(hint_text="Сообщение", border_radius=20, bgcolor="#1E1E1E", expand=True, content_padding=12)

    def send_msg(e):
        if msg_input.value.strip():
            messages.append(("Вы", msg_input.value.strip(), "Сейчас", True))
            msg_input.value = ""
            render_msgs()
            page.update()

    render_msgs()
    top = ft.Container(
        bgcolor="#181818", padding=12,
        content=ft.Row([
            ft.CircleAvatar(content=ft.Text("Р", color=ft.Colors.BLACK, weight=ft.FontWeight.BOLD), bgcolor=ft.Colors.AMBER_400),
            ft.Column([ft.Text("Поддержка", weight=ft.FontWeight.BOLD, size=15), ft.Text("Всегда на связи", size=12, color=ft.Colors.GREY_400)], expand=True, spacing=1),
            ft.Icon(ft.Icons.CALL, color=ft.Colors.BLUE_300),
        ], spacing=10),
    )
    bottom = ft.Container(padding=10, content=ft.Row([msg_input, ft.IconButton(ft.Icons.SEND, icon_color=ft.Colors.BLUE_400, on_click=send_msg)]))
    return ft.Column([top, ft.Container(padding=14, content=chat_col, expand=True), bottom], expand=True, spacing=0)

def build_showcase_view(on_open_certs, on_open_sec, notify):
    promo = ft.Container(
        bgcolor="#1E1E1E", border_radius=20, padding=20,
        content=ft.Column([
            ft.Icon(ft.Icons.SAVINGS, size=64, color=ft.Colors.AMBER_400),
            ft.Text("Откройте вклад\nсо ставкой 14,3%", size=22, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER),
            ft.Text("Надежный способ сохранить деньги и зарабатывать проценты", size=13, color=ft.Colors.GREY_400, text_align=ft.TextAlign.CENTER),
            ft.ElevatedButton("Открыть вклад", bgcolor=ft.Colors.AMBER_400, color=ft.Colors.BLACK, on_click=lambda e: notify("Открытие вклада")),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8),
    )

    def srv_click(label):
        if "справку" in label:
            on_open_certs()
        elif "Безопасность" in label:
            on_open_sec()
        else:
            notify(label)

    services = [(ft.Icons.SHIELD, "Безопасность"), (ft.Icons.ATM, "Найти\nбанкомат"), (ft.Icons.DESCRIPTION, "Заказать\nсправку"), (ft.Icons.MORE_HORIZ, "Все\nсервисы")]
    srv_box = ft.Container(
        bgcolor="#1E1E1E", border_radius=18, padding=14,
        content=ft.Row([
            ft.Column([
                ft.Container(
                    width=54, height=54, bgcolor="#262628", border_radius=14, alignment=ft.alignment.center, ink=True,
                    on_click=lambda e, l=lb: srv_click(l),
                    content=ft.Icon(ic, color=ft.Colors.BLUE_300, size=24),
                ),
                ft.Text(lb, size=11, text_align=ft.TextAlign.CENTER),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6)
            for ic, lb in services
        ], alignment=ft.MainAxisAlignment.SPACE_AROUND),
    )
    save_card = ft.Container(
        bgcolor="#1E1E1E", border_radius=18, padding=16, ink=True, on_click=lambda e: notify("Копить"),
        content=ft.Row([
            ft.Column([ft.Text("Копить", size=17, weight=ft.FontWeight.BOLD), ft.Text("Вклады, накопительные счета\nи инвестиционные продукты", size=12, color=ft.Colors.GREY_400)], expand=True, spacing=4),
            ft.Icon(ft.Icons.ACCOUNT_BALANCE_WALLET, size=44, color=ft.Colors.AMBER_400),
        ]),
    )
    return ft.Container(padding=16, expand=True, content=ft.Column([promo, srv_box, save_card], spacing=14, scroll=ft.ScrollMode.AUTO))
