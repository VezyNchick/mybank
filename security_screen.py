import flet as ft
from storage import save_data

def build_security_view(data, on_back, notify):
    sec_prefs = data.setdefault("security_prefs", {
        "biometrics": False,
        "quick_login": False,
        "auth_code": False,
        "flip_hide": True,
        "start_hidden": False,
    })

    def toggle_pref(key, val):
        sec_prefs[key] = val
        save_data(data)

    def link_row(title, right_text=None):
        right = []
        if right_text:
            right.append(ft.Text(right_text, size=14, color=ft.Colors.GREY_400))
        right.append(ft.Icon(ft.Icons.CHEVRON_RIGHT, size=18, color=ft.Colors.GREY_500))
        return ft.Container(
            ink=True, padding=ft.padding.symmetric(vertical=6),
            on_click=lambda e: notify(title),
            content=ft.Row([
                ft.Text(title, size=15, expand=True),
                ft.Row(right, spacing=4),
            ]),
        )

    def switch_row(title, pref_key, has_help=False):
        left = [ft.Text(title, size=15, expand=True)]
        if has_help:
            left.append(ft.Icon(ft.Icons.HELP_OUTLINE, size=16, color=ft.Colors.GREY_500))
        return ft.Row([
            ft.Row(left, expand=True, spacing=6),
            ft.Switch(
                value=sec_prefs.get(pref_key, False),
                active_color=ft.Colors.BLUE_400,
                on_change=lambda e: toggle_pref(pref_key, e.control.value),
            ),
        ])

    def card_box(title, subtitle, rows, extra_btn=None):
        items = [ft.Text(title, size=17, weight=ft.FontWeight.BOLD)]
        if subtitle:
            items.append(ft.Text(subtitle, size=12, color=ft.Colors.GREY_400))
        items.extend(rows)
        if extra_btn:
            items.append(extra_btn)
        return ft.Container(
            bgcolor="#1E1E1E", padding=16, border_radius=18,
            content=ft.Column(items, spacing=10),
        )

    hero = ft.Container(
        padding=ft.padding.only(top=6, left=6, right=16, bottom=16),
        gradient=ft.LinearGradient(
            begin=ft.alignment.top_center, end=ft.alignment.bottom_center,
            colors=["#423B13", "#121212"],
        ),
        content=ft.Column([
            ft.Row([ft.IconButton(ft.Icons.ARROW_BACK, icon_color=ft.Colors.WHITE, on_click=lambda e: on_back())]),
            ft.Container(
                width=92, height=92, border_radius=26, bgcolor="#2C2C2E",
                alignment=ft.alignment.center,
                content=ft.Icon(ft.Icons.SHIELD, size=56, color=ft.Colors.AMBER_400),
            ),
            ft.Container(height=6),
            ft.Text("Безопасность", size=22, weight=ft.FontWeight.BOLD),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
    )

    promo = ft.Container(
        bgcolor="#1E1E1E", padding=16, border_radius=18,
        content=ft.Row([
            ft.Column([
                ft.Text("Защитим или вернем деньги", size=15, weight=ft.FontWeight.BOLD),
                ft.Text("Подключите, чтобы уберечься от телефонных мошенников", size=12, color=ft.Colors.GREY_400),
                ft.Container(height=4),
                ft.ElevatedButton("Подключить", bgcolor=ft.Colors.AMBER_400, color=ft.Colors.BLACK, on_click=lambda e: notify("Защита подключена")),
            ], expand=True, spacing=4),
            ft.Icon(ft.Icons.WARNING_AMBER_ROUNDED, size=48, color=ft.Colors.RED_400),
        ]),
    )

    s_calls = card_box("Защита звонков", None, [
        link_row("Определитель и блокировка"),
        link_row("Базовый Секретарь"),
    ])

    s_ops = card_box("Безопасность операций", None, [
        link_row("Защита близких"),
        link_row("Защита переводов"),
        link_row("Страховка от мошенников"),
    ])

    s_data = card_box("Данные", None, [
        link_row("Доступы к данным"),
    ])

    s_login = card_box("Вход в приложение", None, [
        link_row("Устройства", "1"),
        switch_row("По отпечатку пальца или скану лица", "biometrics"),
        switch_row("Быстрый вход", "quick_login", has_help=True),
        switch_row("Использовать код из аутентификатора", "auth_code", has_help=True),
        link_row("Контрольные вопросы"),
    ])

    s_hide = card_box("Скрытие балансов", None, [
        switch_row("Скрывать балансы жестом переворота", "flip_hide", has_help=True),
        switch_row("Входить в Т-Банк со скрытым балансом", "start_hidden"),
    ])

    s_help = card_box(
        "Помощь", "Все о безопасности",
        [
            link_row("Как работает услуга «Защитим или вернем деньги»?"),
            link_row("Как подключить защиту звонков?"),
            link_row("В каких случаях можно вернуть деньги?"),
            link_row("Сколько денег мне компенсирует банк?"),
        ],
        extra_btn=ft.ElevatedButton("Узнать больше", bgcolor="#2C2C2E", color=ft.Colors.BLUE_300, width=350, on_click=lambda e: notify("Справка по безопасности")),
    )

    return ft.Column([
        hero,
        ft.Container(
            padding=ft.padding.only(left=16, right=16, bottom=24),
            content=ft.Column([promo, s_calls, s_ops, s_data, s_login, s_hide, s_help], spacing=14),
        ),
    ], scroll=ft.ScrollMode.AUTO, expand=True, spacing=0)
