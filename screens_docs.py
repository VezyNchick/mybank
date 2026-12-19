import flet as ft
from storage import save_data
from screens_docs_part1 import ICONS_MAP, build_fake_edit_screen, build_doc_screen
from avatar_helper import build_user_avatar, attach_avatar_picker

def build_profile_view(data, on_home, on_open_doc, on_open_settings, on_open_certs, on_open_sec, on_open_subs, notify):
    avatar_holder = ft.Container(alignment=ft.alignment.center)
    name_label = ft.Text(data["name"], size=22, weight=ft.FontWeight.BOLD)

    def refresh_avatar():
        avatar_holder.content = ft.Stack(
            width=82,
            height=82,
            controls=[
                build_user_avatar(data, radius=38, icon_size=38, on_click=open_picker_fn),
                ft.Container(
                    right=0,
                    bottom=0,
                    width=24,
                    height=24,
                    border_radius=12,
                    bgcolor="#2563EB",
                    border=ft.border.all(2, "#121212"),
                    alignment=ft.alignment.center,
                    ink=True,
                    on_click=open_picker_fn,
                    content=ft.Icon(ft.Icons.CAMERA_ALT, size=13, color=ft.Colors.WHITE),
                ),
            ],
        )
        if avatar_holder.page:
            avatar_holder.update()

    def open_picker_fn(e):
        pg = e.page
        picker_trigger = attach_avatar_picker(pg, data, refresh_avatar, notify)
        picker_trigger()

    def open_edit_name(e):
        pg = e.page
        name_tf = ft.TextField(label="Имя", value=data.get("name", "Пользователь"), autofocus=True)
        phone_tf = ft.TextField(label="Телефон", value=data.get("phone", "+7 900 000-00-00"))

        def save_name(ev):
            new_name = name_tf.value.strip()
            new_phone = phone_tf.value.strip()
            if not new_name:
                return
            data["name"] = new_name
            if new_phone:
                data["phone"] = new_phone
            save_data(data)
            name_label.value = new_name
            name_label.update()
            pg.close(dlg)
            notify("Профиль обновлён")

        dlg = ft.AlertDialog(
            bgcolor="#1E1E1E",
            title=ft.Text("Редактировать профиль", size=17, weight=ft.FontWeight.BOLD),
            content=ft.Column([name_tf, phone_tf], tight=True, spacing=12),
            actions=[
                ft.TextButton("Отмена", on_click=lambda ev: pg.close(dlg)),
                ft.FilledButton("Сохранить", bgcolor="#FFDD2D", color=ft.Colors.BLACK, on_click=save_name),
            ],
        )
        pg.open(dlg)

    refresh_avatar()

    def tile(title, subtitle, icon, double_tap_fn=None):
        card = ft.Container(
            bgcolor="#1E1E1E", padding=15, border_radius=16, ink=True, on_click=lambda e: notify(title),
            content=ft.Row([
                ft.Column([ft.Text(title, weight=ft.FontWeight.BOLD, size=15), ft.Text(subtitle, size=12, color=ft.Colors.GREY_400)], expand=True, spacing=3),
                ft.Container(ft.Icon(icon, color=ft.Colors.BLUE_400, size=20), bgcolor="#2C2C2E", padding=8, border_radius=12),
            ]),
        )
        if double_tap_fn:
            return ft.GestureDetector(on_double_tap=double_tap_fn, content=card)
        return card

    doc_cards = [
        ft.Container(
            width=125, height=130, bgcolor="#262628", border_radius=16, padding=12, ink=True, on_click=lambda e, k=k: on_open_doc(k),
            content=ft.Column([
                ft.Container(ft.Icon(ICONS_MAP.get(d["icon"], ft.Icons.BADGE), color=ft.Colors.WHITE, size=18), width=36, height=36, bgcolor=d["color"], border_radius=10, alignment=ft.alignment.center),
                ft.Container(expand=True),
                ft.Text(d["title"], weight=ft.FontWeight.BOLD, size=13),
                ft.Text(data["name"], size=11, color=ft.Colors.GREY_400),
            ], spacing=2),
        ) for k, d in data["documents"].items()
    ]
    pro = ft.Container(ft.Text("PRO", size=10, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK), bgcolor=ft.Colors.GREEN_400, padding=ft.padding.symmetric(horizontal=6, vertical=2), border_radius=6)

    docs_box = ft.Container(
        bgcolor="#1E1E1E", padding=15, border_radius=16,
        content=ft.Column([
            ft.Text("Документы", size=17, weight=ft.FontWeight.BOLD),
            ft.Row(doc_cards, scroll=ft.ScrollMode.AUTO, spacing=10),
            ft.ElevatedButton("Добавить документ", bgcolor="#2C2C2E", color=ft.Colors.BLUE_300, width=350, on_click=lambda e: notify("Добавить документ")),
        ], spacing=10),
    )

    sec_row = ft.Row([
        ft.Container(bgcolor="#1E1E1E", padding=14, border_radius=16, expand=True, ink=True, on_click=lambda e: on_open_sec(), content=ft.Column([ft.Icon(ft.Icons.SHIELD_OUTLINED, color=ft.Colors.BLUE_400), ft.Text("Безопасность", weight=ft.FontWeight.BOLD, size=14), ft.Text("Все способы защиты денег", size=11, color=ft.Colors.GREY_400)])),
        ft.Container(bgcolor="#1E1E1E", padding=14, border_radius=16, expand=True, ink=True, on_click=lambda e: on_open_certs(), content=ft.Column([ft.Icon(ft.Icons.DESCRIPTION_OUTLINED, color=ft.Colors.BLUE_400), ft.Text("Справки", weight=ft.FontWeight.BOLD, size=14), ft.Text("Заказать новые и скачать готовые", size=11, color=ft.Colors.GREY_400)])),
    ], spacing=10)

    content = ft.Column([
        ft.Row([ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: on_home()), ft.IconButton(ft.Icons.SETTINGS_OUTLINED, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_open_settings())], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ft.Column([avatar_holder, name_label], horizontal_alignment=ft.CrossAxisAlignment.CENTER, width=390, spacing=6),
        ft.Container(bgcolor="#1E1E1E", padding=15, border_radius=16, ink=True, on_click=lambda e: on_open_subs(), content=ft.Row([
            ft.Column([ft.Row([ft.Text("Подписка", weight=ft.FontWeight.BOLD, size=15), pro]), ft.Text("Больше кэшбэка и бонусов", size=12, color=ft.Colors.GREY_400)]),
            ft.Icon(ft.Icons.CHEVRON_RIGHT, color=ft.Colors.GREY_500),
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)),
        sec_row,
        docs_box,
        tile("Моя карьера", "Подборка вакансий и курсов", ft.Icons.WORK_OUTLINE),
        tile("Заказы", "Все ваши покупки и билеты", ft.Icons.RECEIPT_LONG),
        tile("Отзывы", "Оставьте отзыв о компаниях", ft.Icons.CHAT_BUBBLE_OUTLINE, double_tap_fn=open_edit_name),
    ], spacing=12, scroll=ft.ScrollMode.AUTO)

    return ft.Container(content=content, padding=14, expand=True)
