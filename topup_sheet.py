import flet as ft
from storage import save_data

def build_topup_sheet(page, data, on_amount_submit, notify):
    bank_title_txt = ft.Text(data.get("topup_bank_title", "Альфа-Банк"), size=15, weight=ft.FontWeight.W_500)
    bank_sub_txt = ft.Text(data.get("topup_bank_sub", data.get("name", "Пользователь")), size=12, color=ft.Colors.GREY_400)
    bank_avatar_txt = ft.Text((bank_title_txt.value[:1] or "А").upper(), weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)

    def open_edit_bank(e):
        title_tf = ft.TextField(label="Название банка", value=bank_title_txt.value, autofocus=True)
        sub_tf = ft.TextField(label="Подпись (имя владельца)", value=bank_sub_txt.value)

        def save_bank(ev):
            new_t = title_tf.value.strip() or "Альфа-Банк"
            new_s = sub_tf.value.strip() or data.get("name", "Пользователь")
            data["topup_bank_title"] = new_t
            data["topup_bank_sub"] = new_s
            save_data(data)
            bank_title_txt.value = new_t
            bank_sub_txt.value = new_s
            bank_avatar_txt.value = new_t[:1].upper()
            bank_title_txt.update()
            bank_sub_txt.update()
            bank_avatar_txt.update()
            page.close(dlg)
            notify("Данные банка обновлены")

        dlg = ft.AlertDialog(
            bgcolor="#1E1E1E",
            title=ft.Text("Редактировать счёт пополнения", size=17, weight=ft.FontWeight.BOLD),
            content=ft.Column([title_tf, sub_tf], tight=True, spacing=12),
            actions=[
                ft.TextButton("Отмена", on_click=lambda ev: page.close(dlg)),
                ft.FilledButton("Сохранить", bgcolor="#FFDD2D", color=ft.Colors.BLACK, on_click=save_bank),
            ],
        )
        page.open(dlg)

    header_title = ft.Row([
        ft.Text("Откуда ", size=20, weight=ft.FontWeight.BOLD),
        ft.GestureDetector(
            on_tap=open_edit_bank,
            content=ft.Text("п", size=20, weight=ft.FontWeight.BOLD),
        ),
        ft.Text("ополнить", size=20, weight=ft.FontWeight.BOLD),
    ], spacing=0, tight=True)

    alfa_row = ft.Container(
        ink=True, padding=ft.padding.symmetric(vertical=6),
        on_click=lambda e: (setattr(sheet, "open", False), on_amount_submit("Пополнить")),
        content=ft.Row([
            ft.CircleAvatar(content=bank_avatar_txt, radius=20, bgcolor="#DC2626"),
            ft.Column([bank_title_txt, bank_sub_txt], spacing=1),
        ], spacing=12),
    )

    gift_row = ft.Container(
        ink=True, padding=ft.padding.symmetric(vertical=6),
        on_click=lambda e: (setattr(sheet, "open", False), on_amount_submit("Пополнить")),
        content=ft.Row([
            ft.CircleAvatar(content=ft.Text("🎁", weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE), radius=20, bgcolor="#1E3A8A"),
            ft.Column([ft.Text("0 ₽", size=15, weight=ft.FontWeight.W_500), ft.Text("Сбор на подарок", size=12, color=ft.Colors.GREY_400)], spacing=1),
        ], spacing=12),
    )

    sheet = ft.BottomSheet(
        bgcolor="#1E1E1E",
        content=ft.Container(
            padding=20,
            content=ft.Column([
                ft.Row([header_title, ft.Text("Выбрать банк", size=13, color=ft.Colors.BLUE_300)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                alfa_row,
                gift_row,
                ft.Row([
                    ft.Container(bgcolor="#262628", padding=14, border_radius=16, expand=True, height=90, ink=True, on_click=lambda e: (setattr(sheet, "open", False), on_amount_submit("Пополнить")),
                                 content=ft.Column([ft.Text("Наличными", size=14, weight=ft.FontWeight.W_500), ft.Container(expand=True), ft.Icon(ft.Icons.PAYMENTS, color=ft.Colors.AMBER_400)])),
                    ft.Container(bgcolor="#262628", padding=14, border_radius=16, expand=True, height=90, ink=True, on_click=lambda e: notify("Создать сбор денег"),
                                 content=ft.Column([ft.Text("Создать сбор\nденег", size=14, weight=ft.FontWeight.W_500), ft.Container(expand=True), ft.Icon(ft.Icons.GROUP_ADD, color=ft.Colors.BLUE_300)])),
                ], spacing=10),
            ], tight=True, spacing=14),
        ),
    )
    page.overlay.append(sheet)
    sheet.open = True
    page.update()
