import flet as ft
from contacts_helper import get_all_contacts, open_add_contact_dialog

def build_payments_view(data, on_action, notify):
    def action_circle(icon, label):
        return ft.Column([
            ft.Container(
                ft.Icon(icon, color=ft.Colors.BLUE_300, size=24),
                width=58, height=58, bgcolor="#262628", border_radius=18,
                alignment=ft.alignment.center, ink=True, on_click=lambda e: on_action(label),
            ),
            ft.Text(label, size=11, color=ft.Colors.GREY_300),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5)

    def pay_tile(icon, title, color):
        return ft.Container(
            width=118, height=96, bgcolor="#1E1E1E", border_radius=16, padding=12, ink=True,
            on_click=lambda e: notify(title),
            content=ft.Column([
                ft.Icon(icon, color=color, size=24),
                ft.Container(expand=True),
                ft.Text(title, size=12, weight=ft.FontWeight.W_500),
            ]),
        )

    contacts_row = ft.Row(scroll=ft.ScrollMode.AUTO, spacing=14)

    def render_contacts_row():
        items = []
        for nm, _, ch in get_all_contacts(data):
            short_nm = nm.split()[0] if len(nm) > 10 else nm
            items.append(
                ft.Column([
                    ft.CircleAvatar(
                        content=ft.Text(ch, weight=ft.FontWeight.BOLD, size=14),
                        radius=24, bgcolor="#262628",
                    ),
                    ft.Text(short_nm, size=11, color=ft.Colors.GREY_300),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4)
            )
            items[-1] = ft.Container(
                ink=True,
                on_click=lambda e, full_n=nm: on_action(f"Перевод: {full_n}"),
                content=items[-1],
            )
        contacts_row.controls = items

    render_contacts_row()

    def add_contact_click(e):
        open_add_contact_dialog(e.page, data, lambda: (render_contacts_row(), contacts_row.update()), notify)

    return ft.Column([
        ft.Text("Платежи", size=24, weight=ft.FontWeight.BOLD),
        ft.Container(
            bgcolor="#262628", padding=12, border_radius=16, ink=True, on_click=lambda e: notify("Поиск по платежам"),
            content=ft.Row([ft.Icon(ft.Icons.SEARCH, size=18, color=ft.Colors.GREY_400), ft.Text("Поиск", color=ft.Colors.GREY_400)], spacing=8),
        ),
        ft.Row([
            action_circle(ft.Icons.QR_CODE_SCANNER, "Сканировать"),
            action_circle(ft.Icons.SWAP_HORIZ, "Между счетами"),
            action_circle(ft.Icons.CREDIT_CARD, "По номеру карты"),
            action_circle(ft.Icons.PERSON_OUTLINE, "Себе"),
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ft.Container(
            bgcolor="#1E1E1E", padding=15, border_radius=18,
            content=ft.Column([
                ft.Row([
                    ft.Text("Переводы по телефону", weight=ft.FontWeight.BOLD, size=15),
                    ft.Container(
                        width=30, height=30, border_radius=15, bgcolor="#262628",
                        alignment=ft.alignment.center, ink=True, on_click=add_contact_click,
                        content=ft.Icon(ft.Icons.ADD, size=18, color=ft.Colors.BLUE_300),
                    ),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                contacts_row,
            ], spacing=12),
        ),
        ft.Text("Оплатить", size=17, weight=ft.FontWeight.BOLD),
        ft.Row([
            pay_tile(ft.Icons.PHONE_ANDROID, "Мобильная\nсвязь", ft.Colors.GREEN_400),
            pay_tile(ft.Icons.HOME_WORK, "ЖКХ", ft.Colors.BLUE_400),
            pay_tile(ft.Icons.WIFI, "Интернет\nи ТВ", ft.Colors.PURPLE_300),
        ], scroll=ft.ScrollMode.AUTO, spacing=10),
        ft.Text("Госуслуги и штрафы", size=17, weight=ft.FontWeight.BOLD),
        ft.Row([
            pay_tile(ft.Icons.DIRECTIONS_CAR, "Штрафы ГИБДД", ft.Colors.RED_400),
            pay_tile(ft.Icons.ACCOUNT_BALANCE, "Налоги", ft.Colors.AMBER_400),
            pay_tile(ft.Icons.SCHOOL, "Образование", ft.Colors.CYAN_400),
        ], scroll=ft.ScrollMode.AUTO, spacing=10),
    ], scroll=ft.ScrollMode.AUTO, expand=True, spacing=14)

def build_city_view(notify):
    def city_card(title, sub, icon, bg):
        return ft.Container(
            bgcolor=bg, padding=16, border_radius=18, expand=True, height=115, ink=True, on_click=lambda e: notify(title),
            content=ft.Column([
                ft.Icon(icon, color=ft.Colors.WHITE, size=26),
                ft.Container(expand=True),
                ft.Text(title, weight=ft.FontWeight.BOLD, size=14),
                ft.Text(sub, size=11, color=ft.Colors.WHITE70),
            ], spacing=2),
        )

    return ft.Column([
        ft.Text("Город", size=24, weight=ft.FontWeight.BOLD),
        ft.Row([
            city_card("Супермаркеты", "Кэшбэк до 15%", ft.Icons.SHOPPING_BASKET, "#065F46"),
            city_card("Топливо", "Заправка без очереди", ft.Icons.LOCAL_GAS_STATION, "#1E3A8A"),
        ], spacing=10),
        ft.Row([
            city_card("Афиша", "Кино, концерты, театр", ft.Icons.MOVIE_FILTER, "#581C87"),
            city_card("Путешествия", "Авиабилеты и отели", ft.Icons.FLIGHT_TAKEOFF, "#7C2D12"),
        ], spacing=10),
        ft.Container(
            bgcolor="#1E1E1E", padding=16, border_radius=18, ink=True, on_click=lambda e: notify("Рестораны и кафе"),
            content=ft.Row([
                ft.Column([ft.Text("Рестораны и доставка", weight=ft.FontWeight.BOLD, size=15), ft.Text("Бронирование столиков и скидки", size=12, color=ft.Colors.GREY_400)], expand=True),
                ft.Icon(ft.Icons.RESTAURANT, color=ft.Colors.AMBER_400, size=28),
            ]),
        ),
    ], scroll=ft.ScrollMode.AUTO, expand=True, spacing=12)
