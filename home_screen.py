import flet as ft
from avatar_helper import build_user_avatar

def _fmt_bal(val: float) -> str:
    if val == int(val):
        return f"{int(val):,}".replace(",", " ") + " ₽"
    return f"{val:,.2f}".replace(",", " ").replace(".", ",") + " ₽"

def build_home_view(data, on_profile, on_card, on_search, on_referral, on_action, notify):
    top_notif = ft.Container(
        padding=ft.padding.only(top=8, bottom=4),
        alignment=ft.alignment.center,
        ink=True,
        on_click=lambda e: notify("Все уведомления"),
        content=ft.Row([
            ft.Icon(ft.Icons.NOTIFICATIONS, size=16, color=ft.Colors.WHITE),
            ft.Text("Все уведомления", size=13, weight=ft.FontWeight.W_500, color=ft.Colors.WHITE),
        ], tight=True, spacing=6),
    )

    top_bar = ft.Row([
        build_user_avatar(data, radius=21, icon_size=22, on_click=lambda e: on_profile()),
        ft.Container(
            expand=True,
            height=42,
            bgcolor="#262628",
            border_radius=21,
            padding=ft.padding.symmetric(horizontal=14),
            ink=True,
            on_click=lambda e: on_search(),
            content=ft.Row([
                ft.Icon(ft.Icons.SEARCH, size=20, color=ft.Colors.GREY_400),
                ft.Text("Поиск", size=15, color=ft.Colors.GREY_400),
            ], spacing=8),
        ),
        ft.Container(
            width=42,
            height=42,
            border_radius=21,
            bgcolor="#2A1F4D",
            alignment=ft.alignment.center,
            ink=True,
            on_click=lambda e: on_referral(),
            content=ft.Icon(ft.Icons.CARD_GIFTCARD, size=21, color="#A855F7"),
        ),
    ], spacing=10)

    dots_row = ft.Row([
        ft.Container(width=6, height=6, border_radius=3, bgcolor=ft.Colors.WHITE),
        ft.Container(width=6, height=6, border_radius=3, bgcolor="#4B5563"),
    ], alignment=ft.MainAxisAlignment.CENTER, spacing=6)

    cashback_pill = ft.Container(
        bgcolor="#262628",
        padding=ft.padding.symmetric(horizontal=10, vertical=3),
        border_radius=12,
        ink=True,
        on_click=lambda e: notify("Кэшбэк и бонусы"),
        content=ft.Row([
            ft.Icon(ft.Icons.WORKSPACE_PREMIUM, size=12, color=ft.Colors.GREY_300),
            ft.Text("4 ₽", size=12, weight=ft.FontWeight.W_600, color=ft.Colors.GREY_200),
        ], tight=True, spacing=4),
    )

    bal_val = float(data.get("balance", 0))
    balance_block = ft.Column([
        cashback_pill,
        ft.Text(_fmt_bal(bal_val), size=38, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6)

    card_preview = ft.Container(
        width=225,
        height=94,
        bgcolor="#242321",
        border_radius=ft.border_radius.only(top_left=16, top_right=16),
        border=ft.border.only(
            top=ft.BorderSide(1, "#3A3937"),
            left=ft.BorderSide(1, "#3A3937"),
            right=ft.BorderSide(1, "#3A3937"),
        ),
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        ink=True,
        on_click=lambda e: on_card(),
        content=ft.Row([
            ft.Container(expand=True),
            ft.Container(
                width=74,
                height=94,
                bgcolor="#D4D4D8",
                border_radius=ft.border_radius.only(top_left=22),
                alignment=ft.alignment.center,
                content=ft.Icon(ft.Icons.SHIELD_MOON, size=54, color="#18181B"),
            ),
        ], spacing=0),
    )

    def circle_action(icon_data, label: str, action_key: str):
        return ft.Column([
            ft.Container(
                width=58,
                height=58,
                border_radius=29,
                bgcolor="#262628",
                alignment=ft.alignment.center,
                ink=True,
                on_click=lambda e: on_action(action_key),
                content=ft.Icon(icon_data, size=24, color=ft.Colors.WHITE),
            ),
            ft.Text(label, size=12, color=ft.Colors.GREY_300),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6)

    actions_row = ft.Row([
        circle_action(ft.Icons.ADD, "Пополнить", "Пополнить"),
        circle_action(ft.Icons.CROP_FREE, "Сканировать", "Сканировать"),
        circle_action(ft.Icons.ARROW_FORWARD, "Перевести", "Перевести"),
        circle_action(ft.Icons.CONTACTLESS, "T-Bank Pay", "NFC Pay"),
        circle_action(ft.Icons.SWAP_HORIZ, "Между счетами", "Между счетами"),
    ], scroll=ft.ScrollMode.AUTO, spacing=14)

    spent_sum = sum(float(x.get('val', 0)) for x in data.get('custom_history', []) if not x.get('is_plus'))
    spent_str = f"{int(round(spent_sum)):,} ₽".replace(',', ' ')

    def mini_bar(height_val: int, color_hex: str, icon_data):
        return ft.Container(
            width=18,
            height=height_val,
            bgcolor=color_hex,
            border_radius=5,
            alignment=ft.alignment.bottom_center,
            padding=ft.padding.only(bottom=3),
            content=ft.Icon(icon_data, size=11, color=ft.Colors.BLACK),
        )

    ops_card = ft.Container(
        bgcolor="#1E1E1E",
        border_radius=20,
        padding=16,
        ink=True,
        on_click=lambda e: on_action("История"),
        content=ft.Row([
            ft.Column([
                ft.Text("Операции", size=16, weight=ft.FontWeight.BOLD),
                ft.Text(f"Трат в декабре {spent_str}", size=13, color=ft.Colors.GREY_400),
            ], expand=True, spacing=3),
            ft.Row([
                mini_bar(24, "#F48FB1", ft.Icons.VIDEOGAME_ASSET),
                mini_bar(32, "#4DD0E1", ft.Icons.ATM),
                mini_bar(42, "#4FC3F7", ft.Icons.SWAP_HORIZ),
            ], vertical_alignment=ft.CrossAxisAlignment.END, spacing=4),
        ]),
    )

    cashback_card = ft.Container(
        bgcolor="#1E1E1E",
        border_radius=20,
        padding=16,
        ink=True,
        on_click=lambda e: notify("Кэшбэк и бонусы"),
        content=ft.Row([
            ft.Text("Кэшбэк\nи бонусы", size=16, weight=ft.FontWeight.BOLD, expand=True),
            ft.Row([
                ft.Container(
                    width=36, height=36, border_radius=10, bgcolor="#DC2626", alignment=ft.alignment.center,
                    content=ft.Text("М", size=16, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                ),
                ft.Container(
                    width=36, height=36, border_radius=10, bgcolor=ft.Colors.WHITE, alignment=ft.alignment.center,
                    content=ft.Icon(ft.Icons.PETS, size=18, color="#DC2626"),
                ),
                ft.Container(
                    width=36, height=36, border_radius=10, bgcolor="#D9F99D", alignment=ft.alignment.center,
                    content=ft.Icon(ft.Icons.ECO, size=18, color="#14532D"),
                ),
            ], spacing=6),
        ]),
    )

    return ft.Container(
        bgcolor="#121212",
        expand=True,
        padding=ft.padding.symmetric(horizontal=16),
        content=ft.Column([
            top_notif,
            top_bar,
            dots_row,
            ft.Container(height=4),
            balance_block,
            ft.Container(height=4),
            ft.Container(alignment=ft.alignment.center, content=card_preview),
            ft.Container(height=4),
            actions_row,
            ft.Container(height=6),
            ops_card,
            cashback_card,
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10, scroll=ft.ScrollMode.AUTO),
    )
