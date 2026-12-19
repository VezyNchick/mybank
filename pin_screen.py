import flet as ft
from avatar_helper import build_user_avatar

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
        build_user_avatar(data, radius=32, icon_size=32),
        ft.Text(data.get("name", "Пользователь"), size=20, weight=ft.FontWeight.BOLD),
        ft.Container(height=8),
        ft.Row(dots, alignment=ft.MainAxisAlignment.CENTER, spacing=16),
    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6)

    keypad = ft.Column([
        ft.Row([num_btn(1), num_btn(2), num_btn(3)], alignment=ft.MainAxisAlignment.CENTER, spacing=22),
        ft.Row([num_btn(4), num_btn(5), num_btn(6)], alignment=ft.MainAxisAlignment.CENTER, spacing=22),
        ft.Row([num_btn(7), num_btn(8), num_btn(9)], alignment=ft.MainAxisAlignment.CENTER, spacing=22),
        ft.Row([
            ft.Container(width=76, height=76, alignment=ft.alignment.center, ink=True, on_click=on_clear, content=ft.Text("ВЫЙТИ", size=12, color=ft.Colors.GREY_400)),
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
