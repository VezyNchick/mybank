import flet as ft

def build_cashback_view(on_back, notify):
    top_bar = ft.Row([
        ft.IconButton(ft.Icons.ARROW_BACK, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back()),
        ft.Text("Кэшбэк и бонусы", size=18, weight=ft.FontWeight.BOLD),
    ])

    search = ft.Container(
        bgcolor="#1E1E1E", padding=ft.padding.symmetric(horizontal=14, vertical=10), border_radius=22,
        content=ft.Row([ft.Icon(ft.Icons.SEARCH, size=18, color=ft.Colors.GREY_400), ft.Text("Магазин", color=ft.Colors.GREY_400)], spacing=8),
    )

    promo_banner = ft.Container(
        border_radius=18, padding=16, ink=True, on_click=lambda e: notify("Кэшбэк 22%"),
        gradient=ft.LinearGradient(begin=ft.alignment.center_left, end=ft.alignment.center_right, colors=["#E5E7EB", "#9CA3AF"]),
        content=ft.Row([
            ft.Column([
                ft.Text("Кэшбэк 22%", size=16, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
                ft.Text("За первый заказ в интернет-\nмагазине ROYAL CANIN", size=12, color="#1F2937"),
            ], expand=True, spacing=4),
            ft.Icon(ft.Icons.PETS, size=42, color="#374151"),
        ]),
    )

    def benefit_card(title, icons):
        return ft.Container(
            width=130, height=130, bgcolor="#262628", border_radius=16, padding=12, ink=True, on_click=lambda e: notify(title),
            content=ft.Column([
                ft.Text(title, size=13, weight=ft.FontWeight.W_500),
                ft.Container(expand=True),
                ft.Row([ft.CircleAvatar(content=ft.Icon(ic, size=14, color=ft.Colors.WHITE), radius=14, bgcolor=bg) for ic, bg in icons], spacing=4),
            ]),
        )

    benefits_sec = ft.Container(
        bgcolor="#1E1E1E", padding=16, border_radius=18,
        content=ft.Column([
            ft.Text("Получайте больше выгоды", size=16, weight=ft.FontWeight.BOLD),
            ft.Row([
                benefit_card("Повышенный\nкэшбэк\nв декабре", [(ft.Icons.SHOPPING_BAG, "#6D28D9"), (ft.Icons.FASTFOOD, "#EA580C")]),
                benefit_card("Оплата покупок\nДолями", [(ft.Icons.EQUALIZER, "#111827")]),
                benefit_card("Кэшбэк\nза подписки", [(ft.Icons.PLAY_CIRCLE, "#DB2777")]),
            ], scroll=ft.ScrollMode.AUTO, spacing=10),
        ], spacing=12),
    )

    def friend_card(title, sub):
        return ft.Container(
            width=135, height=130, bgcolor="#262628", border_radius=16, padding=12, ink=True, on_click=lambda e: notify(f"Пригласить: {title}"),
            content=ft.Column([
                ft.Text(title, size=14, weight=ft.FontWeight.BOLD),
                ft.Text(sub, size=12, color=ft.Colors.GREY_400),
                ft.Container(expand=True),
                ft.Row([ft.Icon(ft.Icons.CREDIT_CARD, size=34, color=ft.Colors.GREY_400)], alignment=ft.MainAxisAlignment.END),
            ], spacing=2),
        )

    friends_sec = ft.Container(
        bgcolor="#1E1E1E", padding=16, border_radius=18,
        content=ft.Column([
            ft.Text("Приглашайте друзей", size=16, weight=ft.FontWeight.BOLD),
            ft.Row([
                friend_card("Платинум", "Вам — 5 000 ₽"),
                friend_card("Black", "Вам — 500 ₽"),
                friend_card("Мобайл", "Вам — бонусы"),
            ], scroll=ft.ScrollMode.AUTO, spacing=10),
            ft.ElevatedButton("Выбрать продукт", bgcolor="#2C2C2E", color=ft.Colors.BLUE_300, width=350, on_click=lambda e: notify("Выбор продукта")),
        ], spacing=12),
    )

    day_cashback = ft.Container(
        border_radius=18, padding=16,
        gradient=ft.LinearGradient(begin=ft.alignment.top_left, end=ft.alignment.bottom_right, colors=["#2E1065", "#1E1B4B"]),
        content=ft.Column([
            ft.Row([
                ft.Column([ft.Text("Кэшбэк дня", size=16, weight=ft.FontWeight.BOLD), ft.Text("Самое выгодное сегодня", size=12, color=ft.Colors.GREY_300)], expand=True),
                ft.Row([ft.CircleAvatar(radius=14, bgcolor="#EC4899"), ft.CircleAvatar(radius=14, bgcolor="#0284C7")], spacing=4),
            ]),
            ft.Container(bgcolor="#1E1E1E", padding=10, border_radius=12, content=ft.Text("Заходите 5 дней и получите подарок", size=12, color=ft.Colors.GREY_300)),
        ], spacing=10),
    )

    cats = [(ft.Icons.WORKSPACE_PREMIUM, "Новые"), (ft.Icons.RESTAURANT, "Еда"), (ft.Icons.FLIGHT, "Путешествия"), (ft.Icons.DIRECTIONS_CAR, "Авто"), (ft.Icons.CONTENT_CUT, "Красота")]
    cats_row = ft.Row([
        ft.Column([
            ft.CircleAvatar(content=ft.Icon(ic, color=ft.Colors.BLUE_300, size=22), radius=26, bgcolor="#1E1E1E"),
            ft.Text(lb, size=11, color=ft.Colors.GREY_300),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4)
        for ic, lb in cats
    ], scroll=ft.ScrollMode.AUTO, spacing=14)

    brands = [("Яндекс Лавка", "20%", "#38BDF8"), ("Rostic's", "99%", "#EF4444"), ("Лемана ПРО", "4%", "#16A34A"), ("Магнит", "30%", "#DC2626")]
    brands_row = ft.Row([
        ft.Column([
            ft.Stack([
                ft.CircleAvatar(content=ft.Text(nm[0], size=22, weight=ft.FontWeight.BOLD), radius=30, bgcolor=bg),
                ft.Container(bgcolor=ft.Colors.AMBER_400, padding=ft.padding.symmetric(horizontal=6, vertical=2), border_radius=10, content=ft.Text(pct, size=10, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK)),
            ]),
            ft.Text(nm, size=11, text_align=ft.TextAlign.CENTER, width=70),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4)
        for nm, pct, bg in brands
    ], scroll=ft.ScrollMode.AUTO, spacing=12)

    return ft.Column([
        ft.Container(padding=ft.padding.only(left=6, right=16, top=6), content=top_bar),
        ft.Container(
            padding=ft.padding.only(left=16, right=16, bottom=24), expand=True,
            content=ft.Column([
                search, promo_banner, benefits_sec, friends_sec, day_cashback,
                ft.Text("Кэшбэк у партнеров", size=17, weight=ft.FontWeight.BOLD),
                cats_row,
                ft.Row([ft.Text("Популярные бренды", size=17, weight=ft.FontWeight.BOLD), ft.Text("Все", size=13, color=ft.Colors.BLUE_300)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                brands_row,
            ], spacing=14, scroll=ft.ScrollMode.AUTO),
        ),
    ], expand=True, spacing=0)

