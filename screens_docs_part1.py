import flet as ft
from storage import save_data
from share_sheet import open_share_sheet

ICONS_MAP = {"badge": ft.Icons.BADGE, "shield": ft.Icons.SHIELD}

def build_fake_edit_screen(doc_title, on_close, notify):
    top_bar = ft.Row([
        ft.IconButton(ft.Icons.CLOSE, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_close()),
        ft.Container(expand=True),
        ft.Container(
            width=70, height=5, border_radius=3, bgcolor="#2C2C2E",
            content=ft.Row([ft.Container(width=18, height=5, border_radius=3, bgcolor=ft.Colors.BLUE_400)]),
        ),
        ft.Container(expand=True),
        ft.Container(width=40),
    ])

    is_passport = "паспорт" in doc_title.lower()
    heading = "Изменить данные паспорта" if is_passport else f"Изменить данные: {doc_title}"
    desc = (
        "Добавьте фото трех разворотов паспорта: с ФИО,\nтекущей регистрацией и сведениями о ранее\nвыданных паспортах"
        if is_passport
        else f"Загрузите фото или скан документа ({doc_title}) для проверки и обновления данных"
    )

    add_btn = ft.Container(
        bgcolor="#FFDD2D", border_radius=14, padding=ft.padding.symmetric(vertical=15),
        alignment=ft.alignment.center, ink=True,
        on_click=lambda e: notify("Выберите фото из галереи"),
        content=ft.Text("Добавить фото", size=15, weight=ft.FontWeight.W_600, color=ft.Colors.BLACK),
    )

    return ft.Container(
        bgcolor="#121212", expand=True, padding=ft.padding.only(left=16, right=16, top=10, bottom=24),
        content=ft.Column([top_bar, ft.Container(height=8), ft.Text(heading, size=24, weight=ft.FontWeight.BOLD), ft.Text(desc, size=14, color=ft.Colors.GREY_300), ft.Container(expand=True), add_btn], spacing=10),
    )

def build_doc_screen(page, data, doc_key, on_back, notify):
    doc = data["documents"][doc_key]
    icon_obj = ICONS_MAP.get(doc["icon"], ft.Icons.DESCRIPTION)

    def open_secret_edit(e):
        inputs = {(sec, k): ft.TextField(label=k, value=v) for sec, fields in doc["sections"].items() for k, v in fields.items()}

        def save_edit(ev):
            for (sec, k), tf in inputs.items():
                doc["sections"][sec][k] = tf.value
            save_data(data)
            page.close(dlg)
            on_back(doc_key)

        dlg = ft.AlertDialog(
            title=ft.Text(f"Редактировать: {doc['title']}"),
            content=ft.Column(list(inputs.values()), tight=True, scroll=ft.ScrollMode.AUTO),
            actions=[ft.FilledButton("Сохранить", on_click=save_edit)],
        )
        page.open(dlg)

    def open_fake_edit(e):
        page.controls.clear()
        page.add(build_fake_edit_screen(doc["title"], lambda: on_back(doc_key), notify))
        page.update()

    def action_circle(icon_data, label, click_fn):
        return ft.Column([
            ft.Container(
                width=46, height=46, border_radius=23, bgcolor="#2563EB", alignment=ft.alignment.center,
                ink=True, on_click=click_fn, content=ft.Icon(icon_data, size=22, color=ft.Colors.WHITE),
            ),
            ft.Text(label, size=12, color=ft.Colors.BLUE_300),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6)

    def share_doc(e):
        open_share_sheet(page, f"{doc_key}.pdf", doc["title"], True, notify)

    title_lower = doc["title"].lower()
    if "паспорт" in title_lower:
        doc_buttons = [
            action_circle(ft.Icons.IOS_SHARE, "Поделиться", share_doc),
            action_circle(ft.Icons.EDIT, "Редактировать", open_fake_edit),
        ]
    elif "снилс" in title_lower:
        doc_buttons = [
            action_circle(ft.Icons.IOS_SHARE, "Поделиться", share_doc),
            action_circle(ft.Icons.EDIT, "Редактировать", open_fake_edit),
            action_circle(ft.Icons.DELETE, "Удалить", lambda e: notify("Нельзя удалить основной СНИЛС")),
        ]
    else:
        doc_buttons = [
            action_circle(ft.Icons.IOS_SHARE, "Поделиться", share_doc),
            action_circle(ft.Icons.DELETE, "Удалить", lambda e: notify("Нельзя удалить основной ИНН")),
        ]

    full_fio = ""
    for sec_fields in doc["sections"].values():
        if "ФИО" in sec_fields:
            parts = sec_fields["ФИО"].split()
            if len(parts) >= 2:
                full_fio = f"{parts[1]} {parts[0]}"
            break
    display_name = full_fio if full_fio else data["name"]

    header = ft.Stack([
        ft.Container(height=86, bgcolor=doc["color"]),
        ft.Container(
            padding=ft.padding.only(top=8, left=8, right=16, bottom=18),
            content=ft.Column([
                ft.Row([ft.IconButton(ft.Icons.CLOSE, icon_color=ft.Colors.WHITE, on_click=lambda e: on_back(None))]),
                ft.Container(
                    content=ft.Icon(icon_obj, size=34, color=ft.Colors.WHITE),
                    bgcolor=doc["color"], width=68, height=68, border_radius=34,
                    border=ft.border.all(3, "#1C1C1E"), alignment=ft.alignment.center, ink=True, on_click=open_secret_edit,
                ),
                ft.Container(height=4),
                ft.Text(display_name, size=18, weight=ft.FontWeight.BOLD),
                ft.Text(doc["title"], size=13, color=ft.Colors.GREY_400),
                ft.Container(height=12),
                ft.Row(doc_buttons, alignment=ft.MainAxisAlignment.CENTER, spacing=32),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=2),
        ),
    ])

    body = []
    for sec_name, fields in doc["sections"].items():
        if sec_name != "Основное":
            body.append(ft.Container(padding=ft.padding.only(top=6), content=ft.Text(sec_name, size=18, weight=ft.FontWeight.BOLD)))
        for k, v in fields.items():
            body.append(
                ft.Container(
                    bgcolor="#1E1E1E", padding=14, border_radius=14, ink=True, on_click=lambda e, val=v: notify(val),
                    content=ft.Row([
                        ft.Column([ft.Text(k, size=12, color=ft.Colors.GREY_400), ft.Text(v, size=15)], expand=True, spacing=2),
                        ft.Icon(ft.Icons.COPY, size=18, color=ft.Colors.GREY_500),
                    ]),
                )
            )
    return ft.Column([ft.Container(bgcolor="#1C1C1E", content=header), ft.Container(ft.Column(body, spacing=10), padding=16)], scroll=ft.ScrollMode.AUTO, expand=True, spacing=0)
