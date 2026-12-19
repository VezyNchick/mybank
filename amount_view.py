import flet as ft


def fmt_money(val: float) -> str:
    if val == int(val):
        return f"{int(val):,}".replace(",", " ") + " ₽"
    return f"{val:,.2f}".replace(",", " ").replace(".", ",") + " ₽"


def build_amount_view(data, label: str, on_back, on_execute, notify):
    is_topup = label == "Пополнить" or label.startswith("Пополнение")
    is_between = label == "Перевод между счетами"
    recipient = label.replace("Перевод: ", "").replace("Перевод себе: ", "")

    if is_between:
        from_sub, to_title, to_sub = "с Black", "0 ₽", "на Сбор на подарок"
        to_icon = ft.Icon(ft.Icons.CARD_GIFTCARD, size=18, color=ft.Colors.BLUE_300)
        to_bg = "#1E3A8A"
    elif is_topup:
        from_sub, to_title, to_sub = "с внешнего счёта", fmt_money(data["balance"]), "на Black"
        to_icon = ft.Text("₽", weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)
        to_bg = "#2563EB"
    else:
        from_sub, to_title, to_sub = "с Black", recipient, "получателю"
        if "Озон" in recipient:
            to_icon = ft.Text("ozon", size=10, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)
            to_bg = "#2563EB"
        elif "Альфа" in recipient:
            to_icon = ft.Text("А", size=14, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)
            to_bg = "#DC2626"
        elif "Вайлдберриз" in recipient:
            to_icon = ft.Text("wb", size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)
            to_bg = "#9333EA"
        else:
            to_icon = ft.Icon(ft.Icons.PERSON, size=18, color=ft.Colors.WHITE)
            to_bg = "#2563EB"

    bal_str = fmt_money(data["balance"])
    raw_input = ["0"]

    amount_text = ft.Text("0 ₽", size=48, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)
    action_word = "Пополнить" if is_topup else "Перевести"

    submit_btn = ft.ElevatedButton(
        f"{action_word} 0 ₽",
        bgcolor=ft.Colors.AMBER_400,
        color=ft.Colors.BLACK,
        width=360,
        height=52,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=16)),
    )

    def get_val() -> float:
        s = raw_input[0].replace(",", ".")
        if s.endswith("."):
            s = s[:-1]
        try:
            return float(s) if s else 0.0
        except ValueError:
            return 0.0

    def format_display() -> str:
        s = raw_input[0]
        if "," in s:
            whole, frac = s.split(",", 1)
            whole_fmt = f"{int(whole or 0):,}".replace(",", " ")
            return f"{whole_fmt},{frac} ₽"
        return f"{int(s or 0):,}".replace(",", " ") + " ₽"

    def refresh_ui():
        disp = format_display()
        amount_text.value = disp
        submit_btn.text = f"{action_word} {disp}"
        amount_text.update()
        submit_btn.update()

    def on_key(ch: str):
        cur = raw_input[0]
        if ch == "DEL":
            cur = cur[:-1] if len(cur) > 1 else "0"
        elif ch == ",":
            if "," not in cur:
                cur += ","
        else:
            if cur == "0":
                cur = ch
            else:
                if "," in cur and len(cur.split(",")[1]) >= 2:
                    return
                if len(cur.replace(",", "")) >= 9:
                    return
                cur += ch
        raw_input[0] = cur
        refresh_ui()

    def toggle_kbd(show: bool):
        kbd_container.visible = show
        kbd_container.update()

    def handle_submit(e):
        val = get_val()
        if val <= 0:
            toggle_kbd(True)
            return
        if not is_topup and data["balance"] < val:
            notify("Недостаточно средств")
            return
        on_execute(label, val, is_topup)

    submit_btn.on_click = handle_submit

    def key_btn(label_key: str, is_del: bool = False):
        return ft.Container(
            expand=True,
            height=48,
            bgcolor="#262628",
            border_radius=12,
            alignment=ft.alignment.center,
            ink=True,
            on_click=lambda e, k=label_key: on_key(k),
            content=ft.Icon(ft.Icons.BACKSPACE_OUTLINED, size=20, color=ft.Colors.WHITE)
            if is_del
            else ft.Text(label_key, size=21, weight=ft.FontWeight.W_600, color=ft.Colors.WHITE),
        )

    kbd_container = ft.Container(
        visible=False,
        bgcolor="#1C1C1E",
        padding=ft.padding.only(left=10, right=10, top=6, bottom=12),
        border_radius=ft.border_radius.only(top_left=20, top_right=20),
        content=ft.Column([
            ft.Row([
                ft.Container(width=48),
                ft.Container(width=36, height=4, bgcolor="#3A3A3C", border_radius=2),
                ft.TextButton("Готово", on_click=lambda e: toggle_kbd(False)),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Row([key_btn("1"), key_btn("2"), key_btn("3")], spacing=6),
            ft.Row([key_btn("4"), key_btn("5"), key_btn("6")], spacing=6),
            ft.Row([key_btn("7"), key_btn("8"), key_btn("9")], spacing=6),
            ft.Row([key_btn(","), key_btn("0"), key_btn("DEL", is_del=True)], spacing=6),
        ], spacing=6),
    )

    accounts_card = ft.Container(
        bgcolor="#1E1E1E",
        padding=16,
        border_radius=20,
        content=ft.Column([
            ft.Row([
                ft.CircleAvatar(content=ft.Text("₽", weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE), radius=19, bgcolor="#3B82F6"),
                ft.Column([
                    ft.Text(bal_str, size=15, weight=ft.FontWeight.BOLD),
                    ft.Text(from_sub, size=12, color=ft.Colors.GREY_400),
                ], expand=True, spacing=2),
                ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN, color=ft.Colors.GREY_500),
            ], spacing=12),
            ft.Container(
                padding=ft.padding.only(left=11),
                content=ft.Icon(ft.Icons.ARROW_DOWNWARD, size=16, color=ft.Colors.GREY_500),
            ),
            ft.Row([
                ft.CircleAvatar(content=to_icon, radius=19, bgcolor=to_bg),
                ft.Column([
                    ft.Text(to_title, size=15, weight=ft.FontWeight.BOLD),
                    ft.Text(to_sub, size=12, color=ft.Colors.GREY_400),
                ], expand=True, spacing=2),
                ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN, color=ft.Colors.GREY_500),
            ], spacing=12),
        ], spacing=6),
    )

    return ft.Column([
        ft.Container(
            padding=ft.padding.only(left=6, top=8),
            content=ft.Row([
                ft.IconButton(ft.Icons.ARROW_BACK, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back()),
            ]),
        ),
        ft.Container(
            expand=True,
            alignment=ft.alignment.center,
            ink=True,
            on_click=lambda e: toggle_kbd(True),
            content=amount_text,
        ),
        ft.Container(
            padding=ft.padding.symmetric(horizontal=16, vertical=8),
            content=ft.Column([
                accounts_card,
                submit_btn,
                ft.Container(
                    alignment=ft.alignment.center,
                    padding=ft.padding.only(top=2, bottom=4),
                    content=ft.Text("Без комиссии", size=12, color=ft.Colors.GREY_400),
                ),
            ], spacing=12),
        ),
        kbd_container,
    ], expand=True, spacing=0)
