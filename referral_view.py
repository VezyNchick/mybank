import flet as ft
from share_sheet import open_share_sheet

def build_referral_screen(on_back, notify):
    top_bar = ft.Row([
        ft.IconButton(ft.Icons.ARROW_BACK, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back()),
        ft.Text("Приглашайте друзей", size=18, weight=ft.FontWeight.BOLD),
    ], spacing=6)

    hero_visual = ft.Container(
        height=150, alignment=ft.alignment.center,
        content=ft.Stack([
            ft.Container(
                width=155, height=96, border_radius=14, bgcolor="#FFDD2D", left=85, top=28, rotate=-0.12,
                padding=10, content=ft.Text("Т", size=16, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
            ),
            ft.Container(
                width=155, height=96, border_radius=14, bgcolor="#2C2C2E", left=68, top=22, rotate=-0.22,
                padding=10, content=ft.Text("BLACK", size=11, color=ft.Colors.GREY_400),
            ),
            ft.Container(
                width=155, height=96, border_radius=14, bgcolor="#1C1C1E", left=50, top=18, rotate=-0.32,
                border=ft.border.all(1, "#3A3A3C"), padding=10,
                content=ft.Row([
                    ft.CircleAvatar(radius=16, bgcolor="#D1D5DB", content=ft.Text("₽", size=16, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK)),
                ]),
            ),
        ], width=280, height=145),
    )

    hero_block = ft.Column([
        hero_visual,
        ft.Text("Рекомендуйте Black\nи получайте бонусы", size=22, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER),
        ft.Text("Вы получите 500 ₽, если другу есть 18 лет,\nа друг — 500 ₽", size=13, color=ft.Colors.GREY_400, text_align=ft.TextAlign.CENTER),
        ft.Container(height=6),
        ft.Container(
            bgcolor="#FFDD2D", border_radius=14, padding=ft.padding.symmetric(vertical=14),
            alignment=ft.alignment.center, ink=True,
            on_click=lambda e: open_share_sheet(e.page, "https://tbank.ru", "Приглашение оформить карту Black", False, notify),
            content=ft.Text("Рекомендовать", size=15, weight=ft.FontWeight.W_600, color=ft.Colors.BLACK),
        ),
    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8)

    def prod_card(title, sub, card_bg, slug):
        return ft.Container(
            width=135, height=145, bgcolor="#262628", border_radius=16, padding=12, ink=True,
            on_click=lambda e: open_share_sheet(e.page, f"https://tbank.ru{slug}", f"Рекомендация: {title}", False, notify),
            content=ft.Column([
                ft.Text(title, size=14, weight=ft.FontWeight.BOLD),
                ft.Text(sub, size=11, color=ft.Colors.GREY_400),
                ft.Container(expand=True),
                ft.Row([
                    ft.Container(
                        width=58, height=38, border_radius=8, bgcolor=card_bg, padding=6,
                        content=ft.Text("Т", size=10, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK if card_bg != "#1C1C1E" else ft.Colors.WHITE),
                    )
                ], alignment=ft.MainAxisAlignment.END),
            ], spacing=3),
        )

    other_products = ft.Container(
        bgcolor="#1E1E1E", border_radius=18, padding=16,
        content=ft.Column([
            ft.Text("Другие продукты", size=17, weight=ft.FontWeight.BOLD),
            ft.Row([
                prod_card("Платинум", "Вам — 5 000 ₽", "#9CA3AF", "platinum"),
                prod_card("Black", "Вам — 500 ₽,\nесли другу есть 18", "#1C1C1E", "black"),
                prod_card("Мобайл", "Вам — 500 ₽\nза друга", "#FFDD2D", "mobile"),
            ], scroll=ft.ScrollMode.AUTO, spacing=10),
            ft.Container(
                bgcolor="#2C2C2E", border_radius=12, padding=ft.padding.symmetric(vertical=11),
                alignment=ft.alignment.center, ink=True, on_click=lambda e: notify("Все продукты для рекомендаций"),
                content=ft.Text("Посмотреть все", size=13, color=ft.Colors.BLUE_300, weight=ft.FontWeight.W_500),
            ),
        ], spacing=12),
    )

    def invited_avatar(initials, name_str):
        return ft.Column([
            ft.Stack([
                ft.CircleAvatar(radius=26, bgcolor="#3A3A3C", content=ft.Text(initials, size=16, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)),
                ft.Container(
                    right=0, bottom=0, width=18, height=18, border_radius=9, bgcolor="#22C55E",
                    alignment=ft.alignment.center, content=ft.Icon(ft.Icons.CHECK, size=12, color=ft.Colors.BLACK),
                ),
            ], width=54, height=54),
            ft.Text(name_str, size=11, color=ft.Colors.GREY_300, text_align=ft.TextAlign.CENTER),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6)

    invited_section = ft.Container(
        bgcolor="#1E1E1E", border_radius=18, padding=16,
        content=ft.Column([
            ft.Row([
                ft.Text("Вы пригласили", size=17, weight=ft.FontWeight.BOLD),
                ft.GestureDetector(
                    on_tap=lambda e: notify("Приглашено друзей: 2 (Бонус начислен)"),
                    content=ft.Text("Все", size=14, color=ft.Colors.BLUE_300),
                ),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Row([
                invited_avatar("ЛР", "Людмила\nР."),
                invited_avatar("СД", "Сергей\nД."),
            ], spacing=18),
        ], spacing=12),
    )

    def faq_row(q):
        return ft.Container(
            padding=ft.padding.symmetric(vertical=8), ink=True, on_click=lambda e: notify(q),
            content=ft.Row([
                ft.Text(q, size=14, expand=True),
                ft.Icon(ft.Icons.CHEVRON_RIGHT, size=18, color=ft.Colors.GREY_500),
            ]),
        )

    faq_section = ft.Container(
        bgcolor="#1E1E1E", border_radius=18, padding=16,
        content=ft.Column([
            ft.Text("Дополнительно", size=17, weight=ft.FontWeight.BOLD),
            faq_row("Как привести друга и получить бонусы?"),
            faq_row("В какой срок начислят бонус?"),
            faq_row("Я пригласил друга, но бонус не пришел.\nПочему?"),
            ft.Container(
                bgcolor="#2C2C2E", border_radius=12, padding=ft.padding.symmetric(vertical=11),
                alignment=ft.alignment.center, ink=True, on_click=lambda e: notify("Правила акции «Приведи друга»"),
                content=ft.Text("Как это работает", size=13, color=ft.Colors.BLUE_300, weight=ft.FontWeight.W_500),
            ),
        ], spacing=6),
    )

    return ft.Column([
        ft.Container(padding=ft.padding.only(left=6, right=16, top=6), content=top_bar),
        ft.Container(
            padding=ft.padding.only(left=16, right=16, bottom=24), expand=True,
            content=ft.Column([
                hero_block,
                other_products,
                invited_section,
                faq_section,
            ], spacing=14, scroll=ft.ScrollMode.AUTO),
        ),
    ], expand=True, spacing=0)
