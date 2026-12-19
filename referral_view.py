import flet as ft
from storage import load_data
from share_sheet import open_share_sheet
from referral_parts import build_hero_banner, build_invited_section

def build_referral_screen(*args, **kwargs):
    data = kwargs.get("data")
    on_back = kwargs.get("on_back")
    notify = kwargs.get("notify")

    for a in args:
        if isinstance(a, dict):
            data = a
        elif callable(a):
            if on_back is None:
                on_back = a
            elif notify is None:
                notify = a

    if data is None:
        data = load_data()
    if on_back is None:
        on_back = lambda: None
    if notify is None:
        notify = lambda msg: None

    def product_card(title, sub, box_bg, box_txt_color):
        return ft.Container(
            width=148, height=156, bgcolor="#262628", border_radius=18, padding=14, ink=True,
            on_click=lambda e: open_share_sheet(e.page, "https://tbank.ru", f"Рекомендация: {title}", False, notify),
            content=ft.Column([
                ft.Text(title, size=15, weight=ft.FontWeight.BOLD),
                ft.Text(sub, size=12, color=ft.Colors.GREY_400),
                ft.Container(expand=True),
                ft.Row([
                    ft.Container(
                        width=54, height=36, bgcolor=box_bg, border_radius=8, padding=6,
                        content=ft.Text("T", size=11, weight=ft.FontWeight.BOLD, color=box_txt_color),
                    )
                ], alignment=ft.MainAxisAlignment.END),
            ], spacing=4),
        )

    def faq_row(q_text):
        return ft.Container(
            ink=True, padding=ft.padding.symmetric(vertical=8),
            on_click=lambda e: notify(q_text),
            content=ft.Row([
                ft.Text(q_text, size=14, expand=True),
                ft.Icon(ft.Icons.CHEVRON_RIGHT, size=18, color=ft.Colors.GREY_500),
            ]),
        )

    top_bar = ft.Container(
        padding=ft.padding.only(left=6, right=12, top=8, bottom=4),
        content=ft.Row([
            ft.IconButton(ft.Icons.ARROW_BACK, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back()),
            ft.Text("Приглашайте друзей", size=20, weight=ft.FontWeight.BOLD, expand=True),
        ]),
    )

    recommend_btn = ft.ElevatedButton(
        "Рекомендовать", bgcolor="#FFDD2D", color=ft.Colors.BLACK, width=360, height=48,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=14)),
        on_click=lambda e: open_share_sheet(e.page, "https://tbank.ru", "Рекомендовать Т-Банк", False, notify),
    )

    products_box = ft.Container(
        bgcolor="#1E1E1E", border_radius=20, padding=16,
        content=ft.Column([
            ft.Text("Другие продукты", size=18, weight=ft.FontWeight.BOLD),
            ft.Row([
                product_card("Платинум", "Вам — 5 000 ₽", "#9CA3AF", ft.Colors.BLACK),
                product_card("Black", "Вам — 500 ₽,\nесли другу есть 18", "#18181B", ft.Colors.WHITE),
                product_card("Мобайл", "Бонус до\n30 дней", "#3B82F6", ft.Colors.WHITE),
            ], scroll=ft.ScrollMode.AUTO, spacing=10),
            ft.ElevatedButton(
                "Посмотреть все", bgcolor="#262628", color=ft.Colors.BLUE_300, width=350, height=42,
                style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                on_click=lambda e: notify("Все продукты"),
            ),
        ], spacing=12),
    )

    faq_box = ft.Container(
        bgcolor="#1E1E1E", border_radius=20, padding=16,
        content=ft.Column([
            ft.Text("Дополнительно", size=18, weight=ft.FontWeight.BOLD),
            faq_row("Как привести друга и получить бонусы?"),
            faq_row("В какой срок начислят бонус?"),
            faq_row("Я пригласил друга, но бонус не пришел.\nПочему?"),
            ft.ElevatedButton(
                "Как это работает", bgcolor="#262628", color=ft.Colors.BLUE_300, width=350, height=42,
                style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                on_click=lambda e: notify("Правила акции"),
            ),
        ], spacing=8),
    )

    return ft.Column([
        top_bar,
        ft.Container(
            expand=True, padding=ft.padding.symmetric(horizontal=16),
            content=ft.Column([
                build_hero_banner(),
                recommend_btn,
                products_box,
                build_invited_section(data, notify),
                faq_box,
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=14, scroll=ft.ScrollMode.AUTO),
        ),
    ], expand=True, spacing=6)

build_referral_view = build_referral_screen
