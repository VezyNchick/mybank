import flet as ft
from contacts_helper import get_all_contacts, open_add_contact_dialog

def build_topup_sheet(page, data, on_amount_submit, notify):
    def bank_row(letter, bg, title, sub):
        return ft.Container(
            ink=True, padding=ft.padding.symmetric(vertical=6),
            on_click=lambda e: (setattr(sheet, "open", False), on_amount_submit("Пополнить")),
            content=ft.Row([
                ft.CircleAvatar(content=ft.Text(letter, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE), radius=20, bgcolor=bg),
                ft.Column([ft.Text(title, size=15, weight=ft.FontWeight.W_500), ft.Text(sub, size=12, color=ft.Colors.GREY_400)], spacing=1),
            ], spacing=12),
        )

    sheet = ft.BottomSheet(
        bgcolor="#1E1E1E",
        content=ft.Container(
            padding=20,
            content=ft.Column([
                ft.Row([ft.Text("Откуда пополнить", size=20, weight=ft.FontWeight.BOLD), ft.Text("Выбрать банк", size=13, color=ft.Colors.BLUE_300)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                bank_row("А", "#DC2626", "Альфа-Банк", f"{data['name']} Р."),
                bank_row("🎁", "#1E3A8A", "0 ₽", "Сбор на подарок"),
                ft.Row([
                    ft.Container(bgcolor="#262628", padding=14, border_radius=16, expand=True, height=90, ink=True, on_click=lambda e: (setattr(sheet, "open", False), on_amount_submit("Пополнить")),
                                 content=ft.Column([ft.Text("Наличными", size=14, weight=ft.FontWeight.W_500), ft.Container(expand=True), ft.Icon(ft.Icons.PAYMENTS, color=ft.Colors.AMBER_400)])),
                    ft.Container(bgcolor="#262628", padding=14, border_radius=16, expand=True, height=90, ink=True, on_click=lambda e: notify("Создать сбор денег"),
                                 content=ft.Column([ft.Text("Создать сбор\nденег", size=14, weight=ft.FontWeight.W_500), ft.Container(expand=True), ft.Icon(ft.Icons.GROUP_ADD, color=ft.Colors.BLUE_300)])),
                ], spacing=10),
            ], tight=True, spacing=14),
        ),
    )
    page.overlay.append(sheet)
    sheet.open = True
    page.update()

def build_scanner_view(data, on_back, notify):
    return ft.Column([
        ft.Container(
            expand=True, bgcolor="#262628", padding=16,
            content=ft.Column([
                ft.Row([ft.IconButton(ft.Icons.CLOSE, bgcolor="#141414", icon_color=ft.Colors.WHITE, on_click=lambda e: on_back())]),
                ft.Container(expand=True, alignment=ft.alignment.center, content=ft.Container(width=240, height=240, border=ft.border.all(2, ft.Colors.WHITE70), border_radius=24, alignment=ft.alignment.center, content=ft.Text("Наведите камеру на QR-код", size=12, color=ft.Colors.WHITE70))),
                ft.Row([
                    ft.IconButton(ft.Icons.ATTACH_FILE, bgcolor="#141414", icon_color=ft.Colors.WHITE, on_click=lambda e: notify("Выбор фото QR")),
                    ft.Container(width=62, height=62, border_radius=31, border=ft.border.all(3, ft.Colors.WHITE), padding=4, ink=True, on_click=lambda e: notify("Сканирование..."), content=ft.Container(bgcolor=ft.Colors.WHITE, border_radius=26)),
                    ft.IconButton(ft.Icons.FLASH_ON, bgcolor="#141414", icon_color=ft.Colors.WHITE, on_click=lambda e: notify("Фонарик")),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ]),
        ),
        ft.Container(
            bgcolor="#141414", padding=16,
            content=ft.Container(bgcolor="#1E1E1E", padding=14, border_radius=16, content=ft.Row([
                ft.Icon(ft.Icons.CREDIT_CARD, color=ft.Colors.AMBER_400),
                ft.Text(f"Дебетовая карта • {data['card_last4']}", size=14, weight=ft.FontWeight.W_500),
            ], spacing=10)),
        ),
    ], expand=True, spacing=0)

def build_transfer_view(data, on_back, on_amount_submit, notify):
    contacts_col = ft.Column(spacing=6, scroll=ft.ScrollMode.AUTO)

    def render_contacts():
        contacts_col.controls = [
            ft.Container(
                ink=True, padding=ft.padding.symmetric(vertical=6),
                on_click=lambda e, n=nm: on_amount_submit(f"Перевод: {n}"),
                content=ft.Row([
                    ft.CircleAvatar(content=ft.Text(ch, size=13, weight=ft.FontWeight.BOLD), radius=20, bgcolor="#262628"),
                    ft.Column([ft.Text(nm, size=15, weight=ft.FontWeight.W_500), ft.Text(ph, size=12, color=ft.Colors.GREY_400)], spacing=1),
                ], spacing=12),
            ) for nm, ph, ch in get_all_contacts(data)
        ]

    render_contacts()

    def add_new(e):
        open_add_contact_dialog(e.page, data, lambda: (render_contacts(), contacts_col.update()), notify)

    chips = ft.Row([
        ft.Container(
            bgcolor="#1E1E1E", padding=ft.padding.symmetric(horizontal=14, vertical=8), border_radius=16, ink=True,
            on_click=lambda e, l=lb: on_amount_submit("Перевод между счетами") if l == "Между счетами" else notify(l),
            content=ft.Text(lb, size=13),
        )
        for lb in ["Между счетами", "По номеру карты", "В другую страну"]
    ], scroll=ft.ScrollMode.AUTO, spacing=8)

    return ft.Column([
        ft.Container(padding=ft.padding.only(left=6, right=8, top=6), content=ft.Row([
            ft.IconButton(ft.Icons.CLOSE, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back()),
            ft.Text("Перевести", size=18, weight=ft.FontWeight.BOLD, expand=True),
            ft.IconButton(ft.Icons.ADD, icon_color=ft.Colors.BLUE_300, tooltip="Добавить контакт", on_click=add_new),
        ])),
        ft.Container(padding=ft.padding.symmetric(horizontal=16), content=ft.Column([
            ft.Row([
                ft.Container(bgcolor="#1E1E1E", padding=12, border_radius=14, content=ft.Text("🇷🇺 +7", size=14)),
                ft.Container(bgcolor="#1E1E1E", padding=12, border_radius=14, expand=True, content=ft.Text("Номер или имя", color=ft.Colors.GREY_400, size=14)),
            ], spacing=8),
            chips,
        ], spacing=10)),
        ft.Container(padding=16, expand=True, content=contacts_col),
    ], expand=True, spacing=4)

def build_nfc_view(data, on_back, notify):
    big_card = ft.Container(
        width=260, height=380, border_radius=24, bgcolor="#141414", border=ft.border.all(1, "#2C2C2E"),
        content=ft.Column([
            ft.Container(padding=20, content=ft.Column([
                ft.Text(f"{data['balance']:,} ₽".replace(",", " "), size=18, weight=ft.FontWeight.BOLD),
                ft.Text(f"Дебетовая карта • {data['card_last4']}", size=13, color=ft.Colors.GREY_400),
            ], spacing=4)),
            ft.Container(expand=True),
            ft.Container(
                height=130, bgcolor="#E5E5EA", border_radius=ft.border_radius.only(top_left=40, bottom_left=22, bottom_right=22), padding=16,
                content=ft.Row([ft.Text("МИР", size=16, weight=ft.FontWeight.BOLD, color="#1C1C1E"), ft.Icon(ft.Icons.SHIELD_MOON, size=56, color="#1C1C1E")], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ),
        ]),
    )
    return ft.Column([
        ft.Container(padding=12, content=ft.Row([
            ft.Container(width=36),
            ft.Container(bgcolor="#262628", padding=ft.padding.symmetric(horizontal=12, vertical=4), border_radius=12, content=ft.Text("NFC PAY", size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER_400)),
            ft.IconButton(ft.Icons.CLOSE, icon_color=ft.Colors.GREY_400, on_click=lambda e: on_back()),
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)),
        ft.Row([ft.Icon(ft.Icons.ARROW_UPWARD, size=16, color=ft.Colors.GREY_400), ft.Text("Поднесите телефон к терминалу", size=14, color=ft.Colors.GREY_300)], alignment=ft.MainAxisAlignment.CENTER, spacing=6),
        ft.Container(expand=True, alignment=ft.alignment.center, content=big_card),
        ft.Container(
            margin=16, padding=16, bgcolor="#1E1E1E", border_radius=18, ink=True, on_click=lambda e: notify("Карты лояльности"),
            content=ft.Row([ft.Text("Карты лояльности", size=15, weight=ft.FontWeight.W_500), ft.Icon(ft.Icons.STYLE, color=ft.Colors.BLUE_400)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ),
    ], expand=True, spacing=0)

