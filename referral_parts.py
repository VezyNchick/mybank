import flet as ft
from storage import save_data

def build_hero_banner():
    cards_fan = ft.Stack(
        width=210, height=130,
        controls=[
            ft.Container(left=32, top=22, width=146, height=92, bgcolor="#FFDD2D", border_radius=16, rotate=-0.04),
            ft.Container(left=26, top=16, width=146, height=92, bgcolor="#3A3A3C", border_radius=16, rotate=-0.13),
            ft.Container(
                left=18, top=12, width=146, height=92, bgcolor="#232325", border_radius=16,
                border=ft.border.all(1, "#3F3F46"), rotate=-0.22,
                padding=ft.padding.only(left=16, top=32),
                alignment=ft.alignment.top_left,
                content=ft.Container(
                    width=28, height=28, border_radius=14, bgcolor="#D4D4D8",
                    alignment=ft.alignment.center,
                    content=ft.Text("₽", size=15, weight=ft.FontWeight.BOLD, color="#18181B"),
                ),
            ),
        ],
    )
    return ft.Column([
        cards_fan,
        ft.Text("Рекомендуйте Black\nи получайте бонусы", size=26, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER),
        ft.Text("Вы получите 500 ₽, если другу есть 18 лет,\nа друг — 500 ₽", size=13, color=ft.Colors.GREY_400, text_align=ft.TextAlign.CENTER),
    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8)

def build_invited_section(data: dict, notify):
    invited_row = ft.Row(scroll=ft.ScrollMode.AUTO, spacing=16)

    def open_dialog(page: ft.Page, edit_index=None):
        invited_list = data.setdefault("invited_friends", [])
        existing = invited_list[edit_index] if edit_index is not None else {}

        first_tf = ft.TextField(label="Имя", value=existing.get("first", ""), hint_text="Например: Иван", autofocus=True)
        last_tf = ft.TextField(label="Фамилия (или буква)", value=existing.get("last", ""), hint_text="Например: П.")
        done_sw = ft.Switch(label="Бонус начислен (зелёная галочка)", value=existing.get("done", True))

        def save_friend(ev):
            fn = first_tf.value.strip()
            ln = last_tf.value.strip()
            if not fn:
                notify("Введите имя друга")
                return
            entry = {"first": fn, "last": ln, "done": done_sw.value}
            if edit_index is not None:
                invited_list[edit_index] = entry
            else:
                invited_list.append(entry)
            save_data(data)
            render()
            invited_row.update()
            page.close(dlg)
            notify("Список приглашённых обновлён")

        def delete_friend(ev):
            if edit_index is not None and 0 <= edit_index < len(invited_list):
                invited_list.pop(edit_index)
                save_data(data)
                render()
                invited_row.update()
            page.close(dlg)
            notify("Удалено")

        actions = [
            ft.TextButton("Отмена", on_click=lambda ev: page.close(dlg)),
            ft.FilledButton("Сохранить", bgcolor="#FFDD2D", color=ft.Colors.BLACK, on_click=save_friend),
        ]
        if edit_index is not None:
            actions.insert(0, ft.TextButton("Удалить", style=ft.ButtonStyle(color=ft.Colors.RED_400), on_click=delete_friend))

        dlg = ft.AlertDialog(
            bgcolor="#1E1E1E",
            title=ft.Text("Редактировать друга" if edit_index is not None else "Добавить приглашённого", size=17, weight=ft.FontWeight.BOLD),
            content=ft.Column([first_tf, last_tf, done_sw], tight=True, spacing=12),
            actions=actions,
        )
        page.open(dlg)

    def render():
        invited_list = data.get("invited_friends", [])
        if not invited_list:
            invited_row.controls = [ft.Text("Пока нет приглашённых друзей", size=13, color=ft.Colors.GREY_500)]
            return

        items = []
        for idx, item in enumerate(invited_list):
            fn = item.get("first", "").strip()
            ln = item.get("last", "").strip()
            initials = ((fn[:1] + ln[:1]) if ln else fn[:2]).upper() or "Д"
            badge_bg = "#22C55E" if item.get("done", True) else "#F59E0B"
            badge_ic = ft.Icons.CHECK if item.get("done", True) else ft.Icons.ACCESS_TIME

            avatar_stack = ft.Stack([
                ft.CircleAvatar(radius=26, bgcolor="#3A3A3C", content=ft.Text(initials, size=16, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)),
                ft.Container(
                    right=0, bottom=0, width=18, height=18, border_radius=9, bgcolor=badge_bg,
                    border=ft.border.all(1.5, "#1E1E1E"), alignment=ft.alignment.center,
                    content=ft.Icon(badge_ic, size=11, color=ft.Colors.BLACK),
                ),
            ], width=54, height=54)

            items.append(
                ft.Container(
                    ink=True,
                    on_click=lambda e, i=idx: open_dialog(e.page, i),
                    content=ft.Column([
                        avatar_stack,
                        ft.Text(f"{fn}\n{ln}".strip(), size=12, color=ft.Colors.GREY_300, text_align=ft.TextAlign.CENTER),
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
                )
            )
        invited_row.controls = items

    render()

    return ft.Container(
        bgcolor="#1E1E1E", border_radius=20, padding=16,
        content=ft.Column([
            ft.Row([
                ft.Text("Вы пригласили", size=18, weight=ft.FontWeight.BOLD, expand=True),
                ft.IconButton(ft.Icons.ADD, icon_size=20, icon_color=ft.Colors.BLUE_300, tooltip="Добавить друга", on_click=lambda e: open_dialog(e.page)),
                ft.GestureDetector(on_tap=lambda e: notify("Все приглашённые"), content=ft.Text("Все", size=14, color=ft.Colors.BLUE_300)),
            ], spacing=4),
            invited_row,
        ], spacing=12),
    )
