import flet as ft

def build_subs_view(on_back, notify):
    def perk_box(label, val, dark_card=False):
        return ft.Container(
            bgcolor="#333336" if dark_card else ft.Colors.WHITE,
            padding=ft.padding.symmetric(horizontal=16, vertical=12),
            border_radius=14,
            width=280,
            content=ft.Column([
                ft.Text(label, size=11, color=ft.Colors.GREY_400 if dark_card else ft.Colors.GREY_600, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS),
                ft.Text(val, size=14, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE if dark_card else ft.Colors.BLACK, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS),
            ], spacing=2),
        )

    pro_card = ft.Container(
        width=315, height=540, bgcolor="#76E100", border_radius=24, padding=22,
        content=ft.Column([
            ft.Container(height=10),
            ft.Container(
                bgcolor="#262628", padding=ft.padding.symmetric(horizontal=14, vertical=4), border_radius=14,
                content=ft.Text("PRO", size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
            ),
            ft.Text("Больше выгоды с подпиской", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK, text_align=ft.TextAlign.CENTER),
            ft.Container(height=8),
            perk_box("Повышенный доход по накопительному счету", "8%"),
            perk_box("Увеличенный лимит кэшбэка", "5 000 ₽/мес"),
            perk_box("Бесплатные переводы через СБП", "300 000 ₽/мес"),
            ft.Container(expand=True),
            ft.Container(
                bgcolor=ft.Colors.BLACK, width=280, height=52, border_radius=16, alignment=ft.alignment.center, ink=True,
                on_click=lambda e: notify("Подписка Pro подключена"),
                content=ft.Text("Подключить Pro", size=15, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
            ),
            ft.Container(height=4),
            ft.Text("Все преимущества", size=13, weight=ft.FontWeight.W_500, color=ft.Colors.BLACK),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10),
    )

    prem_card = ft.Container(
        width=315, height=540, bgcolor="#262628", border_radius=24, padding=22,
        content=ft.Column([
            ft.Container(height=10),
            ft.Container(
                bgcolor=ft.Colors.WHITE, padding=ft.padding.symmetric(horizontal=14, vertical=4), border_radius=14,
                content=ft.Text("PREMIUM", size=11, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
            ),
            ft.Text("Новый уровень комфорта", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE, text_align=ft.TextAlign.CENTER),
            ft.Container(height=8),
            perk_box("Доверенные лица", "Поручите работу со счетами в банке", dark_card=True),
            perk_box("Хранение ценностей", "Привезем ячейку куда вам удобно", dark_card=True),
            perk_box("Учебник Т—Ж со скидкой", "50% на любой курс по промокоду", dark_card=True),
            ft.Container(expand=True),
            ft.Container(
                width=280, height=52, border_radius=16, alignment=ft.alignment.center, ink=True,
                gradient=ft.LinearGradient(begin=ft.alignment.center_left, end=ft.alignment.center_right, colors=["#FDE68A", "#F59E0B"]),
                on_click=lambda e: notify("Подписка Premium подключена"),
                content=ft.Text("Подключить Premium", size=15, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
            ),
            ft.Container(height=4),
            ft.Text("Все преимущества", size=13, weight=ft.FontWeight.W_500, color=ft.Colors.WHITE),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10),
    )

    carousel = ft.Row(
        [pro_card, prem_card],
        scroll=ft.ScrollMode.AUTO,
        spacing=16,
    )

    return ft.Column([
        ft.Container(
            padding=ft.padding.only(left=6, right=16, top=6),
            content=ft.Row([ft.IconButton(ft.Icons.ARROW_BACK, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back())]),
        ),
        ft.Container(
            padding=ft.padding.only(left=24, right=24, top=10),
            expand=True,
            alignment=ft.alignment.center,
            content=carousel,
        ),
    ], expand=True, spacing=0)

