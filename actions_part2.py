import flet as ft

def build_between_accounts_view(data, on_back, on_amount_submit):
    bal = f"{data['balance']:,.2f} ₽".replace(",", " ").replace(".", ",")
    return ft.Column([
        ft.Container(padding=ft.padding.only(left=6, top=6), content=ft.Row([ft.IconButton(ft.Icons.ARROW_BACK, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back())])),
        ft.Container(expand=True, alignment=ft.alignment.center, content=ft.Column([
            ft.Text("0 ₽", size=44, weight=ft.FontWeight.BOLD),
            ft.Container(bgcolor="#262628", padding=ft.padding.symmetric(horizontal=12, vertical=4), border_radius=12, content=ft.Text(bal, size=12, color=ft.Colors.GREY_300)),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, tight=True)),
        ft.Container(
            padding=16,
            content=ft.Column([
                ft.Container(
                    bgcolor="#1E1E1E", padding=16, border_radius=18,
                    content=ft.Column([
                        ft.Row([
                            ft.CircleAvatar(content=ft.Text("₽", weight=ft.FontWeight.BOLD), radius=18, bgcolor="#2563EB"),
                            ft.Column([ft.Text(bal, size=15, weight=ft.FontWeight.BOLD), ft.Text("с Black", size=12, color=ft.Colors.GREY_400)], expand=True, spacing=1),
                            ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN, color=ft.Colors.GREY_500),
                        ], spacing=12),
                        ft.Icon(ft.Icons.ARROW_DOWNWARD, size=16, color=ft.Colors.GREY_500),
                        ft.Row([
                            ft.CircleAvatar(content=ft.Icon(ft.Icons.CARD_GIFTCARD, size=18), radius=18, bgcolor="#1E3A8A"),
                            ft.Column([ft.Text("0 ₽", size=15, weight=ft.FontWeight.BOLD), ft.Text("на Сбор на подарок", size=12, color=ft.Colors.GREY_400)], expand=True, spacing=1),
                            ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN, color=ft.Colors.GREY_500),
                        ], spacing=12),
                    ], spacing=8),
                ),
                ft.ElevatedButton("Перевести", bgcolor=ft.Colors.AMBER_400, color=ft.Colors.BLACK, width=360, height=50, on_click=lambda e: on_amount_submit("Перевод между счетами")),
                ft.Container(alignment=ft.alignment.center, content=ft.Text("Без комиссии", size=12, color=ft.Colors.GREY_400)),
            ], spacing=10),
        ),
    ], expand=True, spacing=0)

def build_to_self_view(data, on_back, on_amount_submit):
    phone = data.get("phone", "914 904-37-03").replace("+7 ", "")
    def bank_item(letter, bg, title, sub):
        return ft.Container(
            ink=True, padding=ft.padding.symmetric(vertical=8),
            on_click=lambda e: on_amount_submit(f"Перевод себе: {title}"),
            content=ft.Row([
                ft.CircleAvatar(content=ft.Text(letter, size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE), radius=20, bgcolor=bg),
                ft.Column([ft.Text(title, size=15, weight=ft.FontWeight.W_500), ft.Text(sub, size=12, color=ft.Colors.GREY_400)], spacing=1),
            ], spacing=12),
        )
    return ft.Column([
        ft.Container(padding=ft.padding.only(left=6, top=6), content=ft.Row([ft.IconButton(ft.Icons.CLOSE, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back()), ft.Text("Кому перевести", size=18, weight=ft.FontWeight.BOLD)])),
        ft.Container(padding=16, content=ft.Column([
            ft.Row([
                ft.Container(bgcolor="#1E1E1E", padding=12, border_radius=14, content=ft.Text("🇷🇺 +7", size=14)),
                ft.Container(bgcolor="#1E1E1E", padding=12, border_radius=14, expand=True, content=ft.Row([ft.Text(phone, size=14), ft.Icon(ft.Icons.CLOSE, size=16, color=ft.Colors.GREY_400)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)),
            ], spacing=8),
            ft.Container(height=6),
            bank_item("А", "#DC2626", "Альфа-Банк", f"{data['name']} Р."),
            bank_item("wb", "#9333EA", "Вайлдберриз Банк", "Аноним"),
            bank_item("ozon", "#2563EB", "Озон Банк", "Аноним"),
            bank_item("🏛", "#262628", "Другой банк", "По номеру телефона"),
        ], spacing=8)),
    ], expand=True, spacing=0)

def build_edit_actions_view(data, on_back, notify):
    def rec_row(icon, bg, title, sub):
        return ft.Container(
            padding=ft.padding.symmetric(vertical=6),
            content=ft.Row([
                ft.CircleAvatar(content=ft.Icon(icon, size=18, color=ft.Colors.WHITE), radius=20, bgcolor=bg),
                ft.Column([ft.Text(title, size=15, weight=ft.FontWeight.W_500), ft.Text(sub, size=12, color=ft.Colors.GREY_400)], expand=True, spacing=1),
                ft.IconButton(ft.Icons.ADD, bgcolor="#262628", icon_color=ft.Colors.BLUE_300, on_click=lambda e: notify(f"Добавлено: {title}")),
            ], spacing=12),
        )

    active_chips = ft.Row([
        ft.Column([
            ft.Stack([
                ft.CircleAvatar(content=ft.Icon(ic, size=22), radius=26, bgcolor="#262628"),
                ft.Container(width=18, height=18, border_radius=9, bgcolor=ft.Colors.RED_500, alignment=ft.alignment.center, content=ft.Text("-", size=12, weight=ft.FontWeight.BOLD)),
            ]),
            ft.Text(lb, size=11),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4)
        for ic, lb in [(ft.Icons.CONTACTLESS, "NFC Pay"), (ft.Icons.SWAP_HORIZ, "Между счетами"), (ft.Icons.PERSON, "Себе")]
    ], spacing=16)

    return ft.Column([
        ft.Container(padding=ft.padding.only(left=6, right=16, top=6), content=ft.Row([
            ft.IconButton(ft.Icons.ARROW_BACK, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back()),
            ft.Text("Действия", size=18, weight=ft.FontWeight.BOLD, expand=True),
            ft.TextButton("Сохранить", on_click=lambda e: (notify("Действия сохранены"), on_back())),
        ])),
        ft.Container(padding=16, expand=True, content=ft.Column([
            ft.Container(bgcolor="#1E1E1E", padding=12, border_radius=16, content=ft.Row([ft.Icon(ft.Icons.SEARCH, size=18, color=ft.Colors.GREY_400), ft.Text("Номер, имя или сервис", color=ft.Colors.GREY_400)], spacing=8)),
            active_chips,
            ft.Text("Рекомендуем", size=18, weight=ft.FontWeight.BOLD),
            rec_row(ft.Icons.PHONE_ANDROID, "#16A34A", "Мобильный", data.get("phone", "+7 914 904-37-03")),
            rec_row(ft.Icons.LOCAL_GAS_STATION, "#2563EB", "Топливо", "Заправка с оплатой в приложении"),
            rec_row(ft.Icons.SHOPPING_BASKET, "#22C55E", "Супермаркеты", "Продукты с доставкой до двери"),
            rec_row(ft.Icons.WORKSPACE_PREMIUM, "#3B82F6", "Кэшбэк дня", "Самое выгодное сегодня"),
            rec_row(ft.Icons.CARD_GIFTCARD, "#A855F7", "Призоград", "Тысячи призов за покупки"),
        ], spacing=10, scroll=ft.ScrollMode.AUTO)),
    ], expand=True, spacing=0)
