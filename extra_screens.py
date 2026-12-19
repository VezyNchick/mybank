import time
import flet as ft
from avatar_helper import build_user_avatar
from pin_guard import get_or_create_device_id, format_device_id, verify_pin_for_device

def build_pin_screen(data, on_success):
    dev_id = get_or_create_device_id(data)
    dev_id_str = format_device_id(dev_id)
    code = []
    dots = [ft.Container(width=14, height=14, border_radius=7, bgcolor="#3A3A3C") for _ in range(4)]
    status_txt = ft.Text(f"ID устройства: {dev_id_str}", size=12, color=ft.Colors.GREY_400)

    def refresh_dots(error=False):
        for i in range(4):
            if error:
                dots[i].bgcolor = "#EF4444"
            else:
                dots[i].bgcolor = "#FFDD2D" if i < len(code) else "#3A3A3C"
            dots[i].update()

    def on_digit(d):
        if len(code) < 4:
            code.append(d)
            status_txt.value = f"ID устройства: {dev_id_str}"
            status_txt.color = ft.Colors.GREY_400
            status_txt.update()
            refresh_dots()
            if len(code) == 4:
                entered = "".join(str(x) for x in code)
                if verify_pin_for_device(data, entered):
                    on_success()
                else:
                    refresh_dots(error=True)
                    status_txt.value = "Неверный код доступа"
                    status_txt.color = "#EF4444"
                    status_txt.update()
                    time.sleep(0.5)
                    code.clear()
                    refresh_dots()

    def on_clear(e):
        code.clear()
        refresh_dots()

    def on_backspace(e):
        if code:
            code.pop()
            refresh_dots()

    def num_btn(digit):
        return ft.Container(
            width=76, height=76, border_radius=38, alignment=ft.alignment.center, ink=True,
            on_click=lambda e, d=digit: on_digit(d),
            content=ft.Text(str(digit), size=30, weight=ft.FontWeight.W_400, color=ft.Colors.WHITE),
        )

    top_badge = ft.Container(
        bgcolor="#262628", padding=ft.padding.symmetric(horizontal=10, vertical=5), border_radius=14,
        content=ft.Row([
            ft.Container(
                width=20, height=20, border_radius=6, bgcolor="#FFDD2D", alignment=ft.alignment.center,
                content=ft.Text("Т", size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
            ),
            ft.Text("ID", size=13, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
        ], tight=True, spacing=6),
    )

    profile_block = ft.Column([
        build_user_avatar(data, radius=32, icon_size=32),
        ft.Text(data.get("name", "Пользователь"), size=20, weight=ft.FontWeight.BOLD),
        status_txt,
        ft.Container(height=6),
        ft.Row(dots, alignment=ft.MainAxisAlignment.CENTER, spacing=16),
    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6)

    keypad = ft.Column([
        ft.Row([num_btn(1), num_btn(2), num_btn(3)], alignment=ft.MainAxisAlignment.CENTER, spacing=22),
        ft.Row([num_btn(4), num_btn(5), num_btn(6)], alignment=ft.MainAxisAlignment.CENTER, spacing=22),
        ft.Row([num_btn(7), num_btn(8), num_btn(9)], alignment=ft.MainAxisAlignment.CENTER, spacing=22),
        ft.Row([
            ft.Container(width=76, height=76, alignment=ft.alignment.center, ink=True, on_click=on_clear, content=ft.Text("Выйти", size=13, color=ft.Colors.GREY_400)),
            num_btn(0),
            ft.Container(width=76, height=76, alignment=ft.alignment.center, ink=True, on_click=on_backspace, content=ft.Icon(ft.Icons.BACKSPACE_OUTLINED, size=24, color=ft.Colors.GREY_300)),
        ], alignment=ft.MainAxisAlignment.CENTER, spacing=22),
    ], spacing=10)

    return ft.Container(
        expand=True, padding=ft.padding.symmetric(vertical=24),
        content=ft.Column([
            ft.Container(alignment=ft.alignment.center, content=top_badge),
            ft.Container(expand=True),
            profile_block,
            ft.Container(expand=True),
            keypad,
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
    )

def build_pin_screen(data, on_success):
    code = []
    dots = [ft.Container(width=14, height=14, border_radius=7, bgcolor="#3A3A3C") for _ in range(4)]

    def refresh_dots():
        for i in range(4):
            dots[i].bgcolor = "#FFDD2D" if i < len(code) else "#3A3A3C"
            dots[i].update()

    def on_digit(d):
        if len(code) < 4:
            code.append(d)
            refresh_dots()
            if len(code) == 4:
                on_success()

    def on_clear(e):
        code.clear()
        refresh_dots()

    def on_backspace(e):
        if code:
            code.pop()
            refresh_dots()

    def num_btn(digit):
        return ft.Container(
            width=76, height=76, border_radius=38, alignment=ft.alignment.center, ink=True,
            on_click=lambda e, d=digit: on_digit(d),
            content=ft.Text(str(digit), size=30, weight=ft.FontWeight.W_400, color=ft.Colors.WHITE),
        )

    top_badge = ft.Container(
        bgcolor="#262628", padding=ft.padding.symmetric(horizontal=10, vertical=5), border_radius=14,
        content=ft.Row([
            ft.Container(
                width=20, height=20, border_radius=6, bgcolor="#FFDD2D", alignment=ft.alignment.center,
                content=ft.Text("Т", size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
            ),
            ft.Text("ID", size=13, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
        ], tight=True, spacing=6),
    )

    profile_block = ft.Column([
        build_user_avatar(data, radius=38, icon_size=42),
        ft.Container(height=6),
        ft.Text(data.get("name", "Роман"), size=18, weight=ft.FontWeight.W_500),
        ft.Container(height=12),
        ft.Row(dots, alignment=ft.MainAxisAlignment.CENTER, spacing=16),
    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0)

    keypad = ft.Column([
        ft.Row([num_btn(1), num_btn(2), num_btn(3)], alignment=ft.MainAxisAlignment.SPACE_EVENLY),
        ft.Row([num_btn(4), num_btn(5), num_btn(6)], alignment=ft.MainAxisAlignment.SPACE_EVENLY),
        ft.Row([num_btn(7), num_btn(8), num_btn(9)], alignment=ft.MainAxisAlignment.SPACE_EVENLY),
        ft.Row([
            ft.Container(
                width=76, height=76, border_radius=38, alignment=ft.alignment.center, ink=True, on_click=on_clear,
                content=ft.Text("ВЫЙТИ", size=13, weight=ft.FontWeight.W_500, color=ft.Colors.GREY_400),
            ),
            num_btn(0),
            ft.Container(
                width=76, height=76, border_radius=38, alignment=ft.alignment.center, ink=True, on_click=on_backspace,
                content=ft.Icon(ft.Icons.BACKSPACE_OUTLINED, size=24, color=ft.Colors.GREY_300),
            ),
        ], alignment=ft.MainAxisAlignment.SPACE_EVENLY),
    ], spacing=10)

    return ft.Container(
        bgcolor="#121212", expand=True, padding=ft.padding.only(top=24, bottom=28, left=20, right=20),
        content=ft.Column([
            ft.Row([top_badge], alignment=ft.MainAxisAlignment.CENTER),
            ft.Container(expand=True),
            profile_block,
            ft.Container(expand=True),
            keypad,
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
    )

def build_search_screen(on_back, on_action, notify):
    recent_items = [
        {"title": "Банкоматы", "is_trend": False},
        {"title": "Супермаркеты", "is_trend": False},
        {"title": "Игра квизи", "is_trend": True},
    ]
    recent_col = ft.Column(spacing=4)

    def render_recent(query=""):
        recent_col.controls.clear()
        q = query.strip().lower()
        for item in list(recent_items):
            if q and q not in item["title"].lower():
                continue
            ic = ft.Icons.LOCAL_FIRE_DEPARTMENT if item["is_trend"] else ft.Icons.SEARCH
            ic_color = ft.Colors.BLUE_400 if item["is_trend"] else ft.Colors.BLUE_300
            trail = (
                ft.Container(width=24) if item["is_trend"]
                else ft.IconButton(
                    ft.Icons.CLOSE, icon_size=18, icon_color=ft.Colors.GREY_500,
                    on_click=lambda e, it=item: (recent_items.remove(it), render_recent(search_tf.value), recent_col.update()),
                )
            )
            recent_col.controls.append(
                ft.Container(
                    padding=ft.padding.symmetric(vertical=6, horizontal=4), border_radius=12, ink=True,
                    on_click=lambda e, t=item["title"]: notify(f"Поиск: {t}"),
                    content=ft.Row([
                        ft.Container(
                            width=36, height=36, border_radius=18, bgcolor="#262628", alignment=ft.alignment.center,
                            content=ft.Icon(ic, size=18, color=ic_color),
                        ),
                        ft.Text(item["title"], size=16, expand=True),
                        trail,
                    ], spacing=12),
                )
            )

    search_tf = ft.TextField(
        hint_text="Поиск", border=ft.InputBorder.NONE, autofocus=True, expand=True,
        text_size=16, on_change=lambda e: (render_recent(e.control.value), recent_col.update()),
    )

    top_search = ft.Container(
        bgcolor="#2C2C2E", border_radius=24, padding=ft.padding.only(left=4, right=12),
        content=ft.Row([
            ft.IconButton(ft.Icons.ARROW_BACK, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back()),
            search_tf,
        ], spacing=4),
    )

    popular_tiles = [
        ("Работа", ft.Icons.WORK, "#60A5FA", lambda: notify("Раздел: Работа")),
        ("Оплатить\nпо QR-коду", ft.Icons.QR_CODE_2, "#FACC15", lambda: on_action("Сканировать")),
        ("Кэшбэк\nза подписки", ft.Icons.SUBSCRIPTIONS, "#38BDF8", lambda: notify("Кэшбэк за подписки")),
        ("Супермаркеты", ft.Icons.SHOPPING_BASKET, "#4ADE80", lambda: notify("Категория: Супермаркеты")),
        ("Афиша", ft.Icons.CONFIRMATION_NUMBER, "#F472B6", lambda: notify("Раздел: Афиша")),
        ("Игра «5 букв»", ft.Icons.LOOKS_5, "#FBBF24", lambda: notify("Запуск игры «5 букв»")),
    ]

    def pop_card(title, ic, color, action_fn):
        return ft.Container(
            bgcolor="#1E1E1E", border_radius=16, padding=12, height=115, expand=True, ink=True,
            on_click=lambda e: action_fn(),
            content=ft.Column([
                ft.Text(title, size=13, weight=ft.FontWeight.W_500),
                ft.Container(expand=True),
                ft.Row([
                    ft.Container(
                        width=42, height=42, border_radius=12, bgcolor="#262628", alignment=ft.alignment.center,
                        content=ft.Icon(ic, size=26, color=color),
                    )
                ], alignment=ft.MainAxisAlignment.END),
            ]),
        )

    render_recent()

    grid = ft.Column([
        ft.Row([pop_card(*popular_tiles[0]), pop_card(*popular_tiles[1]), pop_card(*popular_tiles[2])], spacing=8),
        ft.Row([pop_card(*popular_tiles[3]), pop_card(*popular_tiles[4]), pop_card(*popular_tiles[5])], spacing=8),
    ], spacing=8)

    return ft.Container(
        bgcolor="#121212", expand=True, padding=ft.padding.only(left=16, right=16, top=12, bottom=16),
        content=ft.Column([
            top_search,
            recent_col,
            ft.Container(height=6),
            ft.Text("Популярное", size=20, weight=ft.FontWeight.BOLD),
            grid,
        ], spacing=12, scroll=ft.ScrollMode.AUTO),
    )

from pin_screen import build_pin_screen
