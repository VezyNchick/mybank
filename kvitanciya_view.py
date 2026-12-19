import random
from datetime import datetime
import flet as ft
from amount_view import fmt_money
from share_sheet import open_share_sheet
from contacts_helper import get_phone_by_name

def _get_sender_name(data) -> str:
    fio = data.get("documents", {}).get("passport", {}).get("sections", {}).get("Владелец", {}).get("ФИО", "")
    parts = fio.split()
    if len(parts) >= 2:
        return f"{parts[1]} {parts[0]}"
    return f"{data.get('name', 'Пользователь')} Иванов"

def _get_recipient_info(data, label: str, is_topup: bool):
    raw = label.replace("Перевод: ", "").replace("Перевод себе: ", "")
    phone = get_phone_by_name(data, label)
    clean_ph = phone.replace(" ", "").replace("-", "")
    if label == "Перевод между счетами":
        return "Сбор на подарок", phone, "Внутренний перевод между счетами"
    if is_topup:
        return _get_sender_name(data), phone, "Пополнение счета Black"
    if "Озон" in raw or "Вайлдберриз" in raw:
        return "Аноним", phone, f"Внешний перевод по номеру телефона {clean_ph}"
    if "Альфа" in raw or raw == "Себе":
        return f"{data.get('name', 'Пользователь')} Р.", phone, f"Перевод по номеру телефона {clean_ph}"
    return raw, phone, f"Перевод по номеру телефона {clean_ph}"

def _kv_row(left_txt: str, right_txt: str):
    return ft.Row([
        ft.Text(left_txt, size=13, color="#6B7280", expand=True),
        ft.Text(right_txt, size=13, weight=ft.FontWeight.W_500, color="#111827", text_align=ft.TextAlign.RIGHT, expand=True),
    ], vertical_alignment=ft.CrossAxisAlignment.START, spacing=8)

def _build_stamp():
    stamp_box = ft.Container(
        width=235, height=76, border=ft.border.all(1.5, "#2563EB"),
        padding=ft.padding.symmetric(horizontal=8, vertical=6), alignment=ft.alignment.center,
        content=ft.Column([
            ft.Text("АО «ТБАНК»", size=10, weight=ft.FontWeight.BOLD, color="#1D4ED8"),
            ft.Text("БИК 044525974 ИНН 7710140679", size=9, weight=ft.FontWeight.BOLD, color="#1D4ED8"),
            ft.Text("К/С 30101810145250000974", size=9, weight=ft.FontWeight.BOLD, color="#1D4ED8"),
            ft.Text("ШАДРИНА Е. С.", size=10, weight=ft.FontWeight.BOLD, color="#1D4ED8"),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=1, tight=True),
    )
    signature = ft.Container(left=0, bottom=2, rotate=-0.15, content=ft.Icon(ft.Icons.GESTURE, size=54, color="#2563EB"))
    return ft.Container(
        alignment=ft.alignment.center, padding=ft.padding.symmetric(vertical=8),
        content=ft.Stack([ft.Container(padding=ft.padding.only(left=32), content=stamp_box), signature], width=275, height=84),
    )

def build_kvitanciya_view(data, label: str, amount: float, is_topup: bool, on_back, notify):
    now_dt = datetime.now()
    sum_str = fmt_money(amount)
    rec_name, rec_phone, op_desc = _get_recipient_info(data, label, is_topup)

    fields = {
        "dt": now_dt.strftime("%d.%m.%Y %H:%M:%S"),
        "total": sum_str,
        "type": "Между счетами" if label == "Перевод между счетами" else "По номеру телефона",
        "status": "Успешно",
        "amount": sum_str,
        "fee": "0 ₽",
        "sender": _get_sender_name(data),
        "phone": rec_phone,
        "recipient": rec_name,
        "bank": "Т-Банк",
        "sbp_id": f"A63520513079191C0B{random.randint(10000000000, 99999999999)}",
        "desc": op_desc,
        "account": "408178107000****4645",
        "kv_num": f"1-{random.randint(100, 999)}-{random.randint(100, 999)}-{random.randint(100, 999)}-{random.randint(100, 999)}",
    }

    paper_col = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO)

    def open_editor(e):
        pg = e.page
        labels_map = [
            ("dt", "Дата и время"),
            ("total", "Итого (вверху)"),
            ("type", "Перевод (тип)"),
            ("status", "Статус"),
            ("amount", "Сумма"),
            ("fee", "Комиссия"),
            ("sender", "Отправитель"),
            ("phone", "Телефон получателя"),
            ("recipient", "Получатель"),
            ("bank", "Банк получателя"),
            ("sbp_id", "Идентификатор СБП"),
            ("desc", "Описание операции"),
            ("account", "Счет списания"),
            ("kv_num", "Номер квитанции"),
        ]
        inputs = {k: ft.TextField(label=lbl, value=fields[k], text_size=14) for k, lbl in labels_map}

        def save_fields(ev):
            for k, tf in inputs.items():
                fields[k] = tf.value
            render_paper()
            paper_col.update()
            pg.close(dlg)
            notify("Квитанция обновлена")

        dlg = ft.AlertDialog(
            bgcolor="#1E1E1E",
            title=ft.Text("Редактировать квитанцию", size=17, weight=ft.FontWeight.BOLD),
            content=ft.Container(
                width=330,
                height=420,
                content=ft.Column(list(inputs.values()), scroll=ft.ScrollMode.AUTO, spacing=10),
            ),
            actions=[
                ft.TextButton("Отмена", on_click=lambda ev: pg.close(dlg)),
                ft.FilledButton("Сохранить", bgcolor="#FFDD2D", color=ft.Colors.BLACK, on_click=save_fields),
            ],
        )
        pg.open(dlg)

    def render_paper():
        logo = ft.GestureDetector(
            on_tap=open_editor,
            content=ft.Container(
                width=48, height=48, bgcolor="#FFDD2D",
                border_radius=ft.border_radius.only(top_left=8, top_right=8, bottom_left=22, bottom_right=22),
                alignment=ft.alignment.center, content=ft.Text("T", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
            ),
        )
        paper_col.controls = [
            ft.Container(alignment=ft.alignment.center, content=logo),
            ft.Container(height=6),
            ft.Text(fields["dt"], size=11, color="#9CA3AF"),
            ft.Row([
                ft.Text("Итого", size=22, weight=ft.FontWeight.BOLD, color="#111827"),
                ft.Text(fields["total"], size=22, weight=ft.FontWeight.BOLD, color="#111827"),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Divider(height=16, color="#E5E7EB"),
            _kv_row("Перевод", fields["type"]),
            _kv_row("Статус", fields["status"]),
            _kv_row("Сумма", fields["amount"]),
            _kv_row("Комиссия", fields["fee"]),
            _kv_row("Отправитель", fields["sender"]),
            _kv_row("Телефон получателя", fields["phone"]),
            _kv_row("Получатель", fields["recipient"]),
            _kv_row("Банк получателя", fields["bank"]),
            _kv_row("Идентификатор операции СБП", fields["sbp_id"]),
            _kv_row("Описание операции", fields["desc"]),
            _kv_row("Счет списания", fields["account"]),
            ft.Container(height=6),
            _build_stamp(),
            ft.Divider(height=16, color="#E5E7EB"),
            ft.Text(f"Квитанция № {fields['kv_num']}", size=12, weight=ft.FontWeight.W_500, color="#374151"),
            ft.Text("По вопросам зачисления обращайтесь к получателю", size=11, color="#9CA3AF"),
            ft.Text("Служба поддержки fb@tbank.ru", size=11, color="#9CA3AF"),
        ]

    render_paper()

    top_bar = ft.Container(
        bgcolor="#141414", padding=ft.padding.only(left=6, right=8, top=8, bottom=8),
        content=ft.Row([
            ft.IconButton(ft.Icons.ARROW_BACK, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back()),
            ft.Text("Квитанция", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE, expand=True),
            ft.IconButton(
                ft.Icons.SHARE,
                icon_color=ft.Colors.BLUE_300,
                on_click=lambda e: open_share_sheet(e.page, f"receipt_{fields['dt'][:10]}.pdf", f"Квитанция № {fields['kv_num']}", True, notify),
            ),
        ], spacing=0),
    )

    paper = ft.Container(bgcolor=ft.Colors.WHITE, expand=True, padding=ft.padding.symmetric(horizontal=20, vertical=16), content=paper_col)

    return ft.Column([top_bar, paper], expand=True, spacing=0)
