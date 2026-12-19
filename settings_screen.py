import flet as ft
from storage import save_data

def build_settings_view(page, data, on_back, notify):
    addr = data.get("documents", {}).get("passport", {}).get("sections", {}).get("Адрес", {}).get("Адрес регистрации", "г. Братск")
    phone = data.get("phone", "+7 914 904-37-03")

    def edit_field(key, title, current_val):
        tf = ft.TextField(label=title, value=current_val, autofocus=True)
        def save_val(e):
            if key == "phone":
                data["phone"] = tf.value
            elif key == "addr":
                data["documents"]["passport"]["sections"]["Адрес"]["Адрес регистрации"] = tf.value
            save_data(data)
            dlg.open = False
            on_back(open_settings=True)

        dlg = ft.AlertDialog(title=ft.Text(title), content=tf, actions=[ft.FilledButton("Сохранить", on_click=save_val)])
        page.overlay.append(dlg)
        dlg.open = True
        page.update()

    def setting_row(icon, title, subtitle=None, dot=False, on_click=None):
        texts = [ft.Text(title, size=15, weight=ft.FontWeight.W_500)]
        if subtitle:
            texts.append(ft.Text(subtitle, size=12, color=ft.Colors.GREY_400, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS))
        right = [ft.Icon(ft.Icons.CHEVRON_RIGHT, size=18, color=ft.Colors.GREY_500)]
        if dot:
            right.insert(0, ft.Container(width=6, height=6, border_radius=3, bgcolor=ft.Colors.RED_400))

        return ft.Container(
            ink=True, padding=ft.padding.symmetric(vertical=6),
            on_click=on_click or (lambda e: notify(title)),
            content=ft.Row([
                ft.CircleAvatar(content=ft.Icon(icon, size=18, color=ft.Colors.WHITE), radius=18, bgcolor="#2563EB"),
                ft.Column(texts, expand=True, spacing=1),
                ft.Row(right, spacing=6),
            ], spacing=12),
        )

    def section_card(title, right_label, rows):
        head = [ft.Text(title, size=17, weight=ft.FontWeight.BOLD)]
        if right_label:
            head.append(ft.Text(right_label, size=13, color=ft.Colors.BLUE_300))
        return ft.Container(
            bgcolor="#1E1E1E", padding=16, border_radius=18,
            content=ft.Column([ft.Row(head, alignment=ft.MainAxisAlignment.SPACE_BETWEEN), *rows], spacing=10),
        )

    top_bar = ft.Row([
        ft.IconButton(ft.Icons.CLOSE, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back(open_settings=False)),
        ft.Text("Настройки", size=18, weight=ft.FontWeight.BOLD),
    ], spacing=8)

    sec1 = section_card("Ваши данные", "Все", [
        setting_row(ft.Icons.CALL, "Телефон", phone, on_click=lambda e: edit_field("phone", "Телефон", phone)),
        setting_row(ft.Icons.EMAIL, "Почта", "Нужно подтвердить", dot=True),
        setting_row(ft.Icons.HOME, "Адрес", addr, on_click=lambda e: edit_field("addr", "Адрес регистрации", addr)),
    ])

    sec2 = section_card("Безопасность", "Все функции", [
        setting_row(ft.Icons.LOCK, "Доступы к данным"),
        setting_row(ft.Icons.PHONE_ANDROID, "Устройства"),
        setting_row(ft.Icons.LOGIN, "Вход в приложение"),
        setting_row(ft.Icons.VISIBILITY_OFF, "Скрытие баланса"),
    ])

    sec3 = section_card("Приложение", None, [
        setting_row(ft.Icons.FORMAT_PAINT, "Оформление"),
        setting_row(ft.Icons.ACCOUNT_BALANCE_WALLET, "Платежи и переводы"),
        setting_row(ft.Icons.PUBLIC, "Язык", "Русский"),
        setting_row(ft.Icons.VIEW_AGENDA, "Вид главной", "Фокусный"),
    ])

    sec4 = section_card("Дополнительно", None, [
        setting_row(ft.Icons.CHAT, "Связь с банком"),
        setting_row(ft.Icons.INFO, "О приложении"),
    ])

    return ft.Column([
        ft.Container(padding=ft.padding.only(left=6, right=16, top=6), content=top_bar),
        ft.Container(
            padding=ft.padding.only(left=16, right=16, bottom=24), expand=True,
            content=ft.Column([
                sec1, sec2, sec3, sec4,
                ft.Container(alignment=ft.alignment.center, padding=10, content=ft.Text("Версия 8.9.0 (13590)", size=12, color=ft.Colors.GREY_500)),
            ], spacing=14, scroll=ft.ScrollMode.AUTO),
        ),
    ], expand=True, spacing=0)
