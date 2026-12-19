import flet as ft

def build_certs_view(on_back, notify):
    def cert_row(icon, title, subtitle=None):
        texts = [ft.Text(title, size=16, weight=ft.FontWeight.W_500)]
        if subtitle:
            texts.append(ft.Text(subtitle, size=13, color=ft.Colors.GREY_400))

        return ft.Container(
            ink=True,
            padding=ft.padding.symmetric(vertical=8),
            on_click=lambda e: notify(f"Сформирована: {title}"),
            content=ft.Row([
                ft.CircleAvatar(
                    content=ft.Icon(icon, size=20, color=ft.Colors.WHITE),
                    radius=22,
                    bgcolor="#2563EB",
                ),
                ft.Column(texts, expand=True, spacing=2),
            ], spacing=14),
        )

    items = [
        cert_row(ft.Icons.DESCRIPTION, "О движении средств", "С операциями за период"),
        cert_row(ft.Icons.NOTE_ADD, "Заявление на перевод зарплаты", "Чтобы получать её на карту Т-Банка"),
        cert_row(ft.Icons.ACCOUNT_BALANCE, "С реквизитами счета", "Для переводов"),
        cert_row(ft.Icons.ACCOUNT_BALANCE_WALLET, "О доступном остатке", "По счету или карте"),
        cert_row(ft.Icons.FACT_CHECK, "Для подачи декларации", "Для госслужащих и их родственников"),
        cert_row(ft.Icons.RECEIPT_LONG, "2-НДФЛ", "О доходах"),
        cert_row(ft.Icons.VERIFIED_USER, "О договоре с банком", "С датой заключения и номером договора"),
        cert_row(ft.Icons.MORE_HORIZ, "Другая справка"),
    ]

    top_bar = ft.Row([
        ft.IconButton(ft.Icons.ARROW_BACK, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back()),
    ])

    return ft.Column([
        ft.Container(padding=ft.padding.only(left=6, right=16, top=6), content=top_bar),
        ft.Container(
            padding=ft.padding.only(left=18, right=18, bottom=24),
            expand=True,
            content=ft.Column([
                ft.Text("Заказать справку", size=28, weight=ft.FontWeight.BOLD),
                ft.Container(height=6),
                *items,
            ], spacing=8, scroll=ft.ScrollMode.AUTO),
        ),
    ], expand=True, spacing=0)
