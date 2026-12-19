from datetime import datetime
import flet as ft
from amount_view import fmt_money
from kvitanciya_view import build_kvitanciya_view

CONTACTS_PHONES = {
    "Мама": "+7 908 669-04-51",
    "Баба Галя": "+7 950 108-23-60",
    "Лмпьиир": "+7 950 108-23-60",
    "Амалия": "+7 908 667-21-76",
    "Максим": "+7 958 851-08-09",
    "Мариана": "+7 983 468-80-39",
    "Марианна Б.": "+7 983 468-80-39",
    "Александр Комп": "+7 999 641-84-95",
    "Виктория М.": "+7 914 882-19-40",
    "Мадина М.": "+7 950 091-44-12",
    "Людмила Р.": "+7 908 645-77-31",
}

def _format_op_date(ts, fallback_date: str) -> str:
    if ts:
        months = [
            "января", "февраля", "марта", "апреля", "мая", "июня",
            "июля", "августа", "сентября", "октября", "ноября", "декабря",
        ]
        dt = datetime.fromtimestamp(ts)
        return f"{dt.day} {months[dt.month - 1]}, {dt.strftime('%H:%M')}"
    return fallback_date

def _build_avatar(title: str, letter: str, bg: str):
    if "Озон" in title:
        return ft.CircleAvatar(
            radius=36, bgcolor="#2563EB",
            content=ft.Column([
                ft.Text("ozon", size=15, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                ft.Text("банк", size=14, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
            ], spacing=0, alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        )
    if "Альфа" in title:
        return ft.CircleAvatar(radius=36, bgcolor="#DC2626", content=ft.Text("А", size=30, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE))
    if "Вайлдберриз" in title:
        return ft.CircleAvatar(radius=36, bgcolor="#9333EA", content=ft.Text("wb", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE))
    txt_color = ft.Colors.BLACK if bg == ft.Colors.AMBER_400 else ft.Colors.WHITE
    return ft.CircleAvatar(radius=36, bgcolor=bg, content=ft.Text(letter, size=26, weight=ft.FontWeight.BOLD, color=txt_color))

def _action_tile(icon_data, label: str, on_click, fixed_width=None):
    return ft.Container(
        width=fixed_width,
        expand=(fixed_width is None),
        height=74,
        bgcolor="#1C2434",
        border_radius=16,
        ink=True,
        on_click=on_click,
        alignment=ft.alignment.center,
        padding=ft.padding.symmetric(horizontal=6),
        content=ft.Column([
            ft.Icon(icon_data, size=22, color=ft.Colors.BLUE_400),
            ft.Text(label, size=11, color=ft.Colors.BLUE_300, text_align=ft.TextAlign.CENTER, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, alignment=ft.MainAxisAlignment.CENTER, spacing=6),
    )

def _build_requisites_card(data, raw_title: str, clean_name: str, is_plus: bool):
    own_phone = data.get("phone", "+7 914 904-37-03")
    if is_plus and raw_title != "Пополнение":
        field_label = "Отправитель"
        field_value = clean_name
    else:
        field_label = "Номер телефона"
        field_value = CONTACTS_PHONES.get(clean_name, own_phone)

    return ft.Container(
        bgcolor="#1E1E1E", padding=16, border_radius=20, width=360,
        content=ft.Column([
            ft.Text("Реквизиты", size=18, weight=ft.FontWeight.BOLD),
            ft.Container(height=4),
            ft.Text(field_label, size=12, color=ft.Colors.GREY_400),
            ft.Text(field_value, size=15, weight=ft.FontWeight.W_500),
        ], spacing=3),
    )

def build_op_details_view(data, op_info: dict, on_back, notify):
    raw_title = op_info.get("title", "Перевод")
    sub_cat = op_info.get("sub", "Переводы")
    amount_str = op_info.get("amount", "-36 ₽")
    is_plus = op_info.get("is_plus", False)
    letter = op_info.get("letter", "Р")
    bg = op_info.get("bg", ft.Colors.AMBER_400)
    note = op_info.get("note")
    date_header = _format_op_date(op_info.get("ts"), op_info.get("date_label", "Сегодня, 13:13"))

    clean_name = raw_title.replace("Перевод: ", "").replace("Перевод себе: ", "")
    display_title = "Себе в другой банк" if raw_title.startswith("Перевод себе:") else clean_name
    bal_str = fmt_money(float(data.get("balance", 0)))
    card_name = "Дебетовая карта" if "банкомат" in raw_title.lower() else "Black"

    try:
        num_val = float(amount_str.replace("+", "").replace("-", "").replace("–", "").replace("₽", "").replace(" ", "").replace(",", "."))
    except ValueError:
        num_val = 0.0

    def open_kvitanciya(e):
        pg = e.page
        pg.controls.clear()
        pg.add(build_kvitanciya_view(
            data=data,
            label=raw_title,
            amount=num_val,
            is_topup=is_plus,
            on_back=lambda: (pg.controls.clear(), pg.add(root_view), pg.update()),
            notify=notify,
        ))
        pg.update()

    top_bar = ft.Container(
        padding=ft.padding.only(left=6, right=48, top=8, bottom=4),
        content=ft.Row([
            ft.IconButton(ft.Icons.ARROW_BACK, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back()),
            ft.Text(date_header, size=17, weight=ft.FontWeight.W_600, color=ft.Colors.WHITE, expand=True, text_align=ft.TextAlign.CENTER),
        ]),
    )

    cat_badge = ft.Row([
        ft.Container(
            bgcolor="#1E1E1E", padding=ft.padding.symmetric(horizontal=12, vertical=6), border_radius=16,
            content=ft.Row([
                ft.Icon(ft.Icons.ATM if sub_cat == "Наличные" else ft.Icons.SWAP_HORIZ, size=15, color="#22D3EE"),
                ft.Text(sub_cat, size=13, color=ft.Colors.GREY_200),
            ], tight=True, spacing=6),
        ),
        ft.Container(
            width=28, height=28, border_radius=14, bgcolor="#1E1E1E", alignment=ft.alignment.center, ink=True,
            on_click=lambda e: notify("Изменить категорию"),
            content=ft.Icon(ft.Icons.EDIT, size=14, color=ft.Colors.BLUE_300),
        ),
    ], alignment=ft.MainAxisAlignment.CENTER, spacing=8)

    if is_plus:
        actions_row = ft.Row([
            _action_tile(ft.Icons.DO_NOT_DISTURB_ALT, "Не учитывать", lambda e: notify("Операция скрыта из статистики"), fixed_width=105),
            _action_tile(ft.Icons.REPLY, "Вернуть", lambda e: notify(f"Возврат: {clean_name}"), fixed_width=105),
        ], alignment=ft.MainAxisAlignment.CENTER, spacing=12)
    else:
        actions_row = ft.Row([
            _action_tile(ft.Icons.STAR, "Избранное", lambda e: notify("Добавлено в избранное")),
            _action_tile(ft.Icons.FORWARD, "Повторить", lambda e: notify("Повтор операции")),
            _action_tile(ft.Icons.DO_NOT_DISTURB_ALT, "Не учитывать", lambda e: notify("Операция скрыта из статистики")),
            _action_tile(ft.Icons.CONTRAST, "Разделить", lambda e: notify("Разделить счёт с друзьями")),
        ], spacing=8)

    sec_header = "Снятие наличных" if "банкомат" in raw_title.lower() else ("Пополнение" if is_plus else "Перевод со счета")

    account_card = ft.Container(
        bgcolor="#1E1E1E", padding=16, border_radius=20,
        content=ft.Column([
            ft.Row([
                ft.Text(sec_header, size=18, weight=ft.FontWeight.BOLD),
                ft.GestureDetector(
                    on_tap=open_kvitanciya,
                    content=ft.Text("Справка", size=14, color=ft.Colors.BLUE_300, weight=ft.FontWeight.W_500),
                ),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Container(height=6),
            ft.Row([
                ft.CircleAvatar(radius=19, bgcolor="#3B82F6", content=ft.Text("₽", weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)),
                ft.Column([
                    ft.Text(card_name, size=15, weight=ft.FontWeight.W_500),
                    ft.Text(bal_str, size=13, color=ft.Colors.GREY_400),
                ], expand=True, spacing=2),
                ft.Icon(ft.Icons.CHEVRON_RIGHT, color=ft.Colors.GREY_500),
            ], spacing=12),
        ], spacing=6),
    )

    center_items = [
        ft.Container(height=6),
        _build_avatar(raw_title, letter, bg),
        ft.Container(height=2),
        ft.Text(display_title, size=17, weight=ft.FontWeight.W_500),
        cat_badge,
        ft.Container(height=2),
        ft.Text(amount_str, size=36, weight=ft.FontWeight.BOLD, color="#4ADE80" if is_plus else ft.Colors.WHITE),
    ]
    if note:
        center_items.append(
            ft.Container(
                bgcolor="#262628", padding=ft.padding.symmetric(horizontal=14, vertical=7), border_radius=16,
                content=ft.Text(note, size=13, color=ft.Colors.GREY_200),
            )
        )
    center_items.extend([
        ft.Container(height=6),
        actions_row,
        ft.Container(height=4),
        account_card,
        _build_requisites_card(data, raw_title, clean_name, is_plus),
    ])

    root_view = ft.Column([
        top_bar,
        ft.Container(
            expand=True, padding=ft.padding.symmetric(horizontal=16),
            content=ft.Column(center_items, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8, scroll=ft.ScrollMode.AUTO),
        ),
    ], expand=True, spacing=0)

    return root_view
