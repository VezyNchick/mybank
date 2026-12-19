import math
import flet as ft
import flet.canvas as cv

def _t_avatar():
    return ft.CircleAvatar(
        radius=20, bgcolor="#FFDD2D",
        content=ft.Text("Т", size=17, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
    )

def _ozon_avatar():
    return ft.CircleAvatar(
        radius=20, bgcolor="#2563EB",
        content=ft.Column([
            ft.Text("ozon", size=9, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
            ft.Text("банк", size=8, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
        ], spacing=0, alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
    )

def _donut_widget(is_spent: bool):
    if not is_spent:
        shapes = [
            cv.Arc(x=18, y=18, width=144, height=144, start_angle=0, sweep_angle=2 * math.pi, use_center=False, paint=ft.Paint(color="#4FC3F7", stroke_width=24, style=ft.PaintingStyle.STROKE)),
        ]
        overlays = [
            ft.Container(top=10, left=81, content=ft.Icon(ft.Icons.SWAP_HORIZ, size=16, color=ft.Colors.WHITE)),
            ft.Container(bottom=0, left=73, content=ft.Text("100%", size=11, color=ft.Colors.GREY_400)),
        ]
    else:
        shapes = [
            cv.Arc(x=18, y=18, width=144, height=144, start_angle=-math.pi / 2 + 0.04, sweep_angle=2 * math.pi * 0.80 - 0.04, use_center=False, paint=ft.Paint(color="#4FC3F7", stroke_width=24, style=ft.PaintingStyle.STROKE)),
            cv.Arc(x=18, y=18, width=144, height=144, start_angle=-math.pi / 2 + 2 * math.pi * 0.80 + 0.04, sweep_angle=2 * math.pi * 0.12 - 0.04, use_center=False, paint=ft.Paint(color="#4DD0E1", stroke_width=24, style=ft.PaintingStyle.STROKE)),
            cv.Arc(x=18, y=18, width=144, height=144, start_angle=-math.pi / 2 + 2 * math.pi * 0.92 + 0.04, sweep_angle=2 * math.pi * 0.08 - 0.04, use_center=False, paint=ft.Paint(color="#F48FB1", stroke_width=24, style=ft.PaintingStyle.STROKE)),
        ]
        overlays = [
            ft.Container(top=2, left=60, content=ft.Text("8%", size=11, color=ft.Colors.GREY_400)),
            ft.Container(top=32, left=8, content=ft.Text("12%", size=11, color=ft.Colors.GREY_400)),
            ft.Container(bottom=4, right=28, content=ft.Text("80%", size=11, color=ft.Colors.GREY_400)),
            ft.Container(top=15, left=74, content=ft.Icon(ft.Icons.VIDEOGAME_ASSET, size=13, color=ft.Colors.WHITE)),
            ft.Container(top=38, left=34, content=ft.Icon(ft.Icons.ATM, size=14, color=ft.Colors.WHITE)),
            ft.Container(bottom=16, left=82, content=ft.Icon(ft.Icons.SWAP_HORIZ, size=15, color=ft.Colors.WHITE)),
        ]

    return ft.Stack(
        width=180, height=185,
        controls=[
            cv.Canvas(shapes, width=180, height=180),
            *overlays,
        ],
    )

def build_analytics_section(data, is_spent: bool, row_fn, notify):
    custom_sum = sum(h.get("val", 0) for h in data.get("custom_history", []) if h.get("is_plus") != is_spent)
    total_val = int(round((4154 if is_spent else 6286) + custom_sum))
    total_str = f"{total_val:,} ₽".replace(",", " ")
    prev_str = "↓ 8 905 ₽" if is_spent else "↓ 6 705 ₽"

    header_block = ft.Column([
        ft.Row([
            ft.Text(total_str, size=32, weight=ft.FontWeight.BOLD),
            ft.Container(
                bgcolor="#262628", padding=ft.padding.symmetric(horizontal=8, vertical=3), border_radius=12,
                content=ft.Text(prev_str, size=11, color=ft.Colors.GREY_400),
            ),
        ], spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        ft.Text("Траты" if is_spent else "Доходы", size=13, color=ft.Colors.GREY_400),
    ], spacing=2)

    period_bar = ft.Row([
        ft.Container(
            expand=True, bgcolor="#1E1E1E", border_radius=18, padding=3,
            content=ft.Row([
                ft.Container(
                    expand=True, bgcolor="#3A3A3C" if p == "Мес" else ft.Colors.TRANSPARENT,
                    padding=ft.padding.symmetric(vertical=7), border_radius=15, alignment=ft.alignment.center,
                    content=ft.Text(p, size=13, weight=ft.FontWeight.W_500 if p == "Мес" else ft.FontWeight.NORMAL),
                )
                for p in ["Нед", "Мес", "Год"]
            ], spacing=0),
        ),
        ft.Container(
            bgcolor="#1E1E1E", border_radius=18, padding=ft.padding.symmetric(horizontal=10, vertical=7),
            content=ft.Row([
                ft.Icon(ft.Icons.DONUT_LARGE, size=17, color=ft.Colors.WHITE),
                ft.Icon(ft.Icons.BAR_CHART, size=17, color=ft.Colors.GREY_500),
            ], spacing=10),
        ),
    ], spacing=8)

    if is_spent:
        transfers_sum = f"{3336 + int(round(custom_sum)):,}".replace(",", " ")
        chips = [
            (ft.Icons.SWAP_HORIZ, "#4FC3F7", f"Переводы {transfers_sum} ₽"),
            (ft.Icons.ATM, "#4DD0E1", "Наличные 500 ₽"),
            (ft.Icons.VIDEOGAME_ASSET, "#F48FB1", "Цифровые това 318 ₽"),
        ]
    else:
        chips = [(ft.Icons.SWAP_HORIZ, "#4FC3F7", f"Переводы {total_str}")]

    chips_row = ft.Row([
        ft.Container(
            bgcolor="#1E1E1E", padding=ft.padding.symmetric(horizontal=10, vertical=7), border_radius=16,
            ink=True, on_click=lambda e, t=txt: notify(t),
            content=ft.Row([
                ft.CircleAvatar(radius=10, bgcolor=bg_c, content=ft.Icon(ic, size=12, color=ft.Colors.BLACK)),
                ft.Text(txt, size=12, weight=ft.FontWeight.W_500),
            ], tight=True, spacing=6),
        )
        for ic, bg_c, txt in chips
    ], wrap=True, spacing=8, run_spacing=8)

    def date_hdr(d_str: str, s_str: str):
        return ft.Container(
            padding=ft.padding.only(top=8, bottom=2),
            content=ft.Row([
                ft.Text(d_str, size=18, weight=ft.FontWeight.BOLD),
                ft.Text(s_str, size=13, color=ft.Colors.GREY_400),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        )

    history_rows = []
    for h in data.get("custom_history", []):
        if h.get("is_plus") != is_spent:
            history_rows.append(row_fn("Т", "#FFDD2D", h["title"], "Переводы", h["amount"], h["is_plus"], ts=h.get("ts"), custom_avatar=_t_avatar()))

    if not is_spent:
        history_rows.extend([
            date_hdr("Сегодня", "+2 200 ₽"),
            row_fn("O", "#2563EB", "Себе из другого банка", "Переводы", "+36 ₽", True, date_label="Сегодня, 13:13", custom_avatar=_ozon_avatar()),
            row_fn("Т", "#FFDD2D", "Людмила Р.", "Переводы", "+2 200 ₽", True, date_label="Сегодня, 11:40", custom_avatar=_t_avatar()),
            date_hdr("16 декабря", "+36 ₽"),
            row_fn("А", "#DC2626", "Марианна Б.", "Переводы", "+36 ₽", True, "Перевод денежных средств", date_label="16 декабря, 18:22"),
            date_hdr("15 декабря", "+100 ₽"),
            row_fn("Т", "#FFDD2D", "Виктория М.", "Переводы", "+100 ₽", True, date_label="15 декабря, 14:10", custom_avatar=_t_avatar()),
            date_hdr("10 декабря", "+100 ₽"),
            row_fn("С", "#16A34A", "Мадина М.", "Переводы", "+100,02 ₽", True, date_label="10 декабря, 16:32"),
            date_hdr("9 декабря", "+200 ₽"),
            row_fn("Т", "#FFDD2D", "Виктория М.", "Переводы", "+200 ₽", True, date_label="9 декабря, 15:18", custom_avatar=_t_avatar()),
            date_hdr("7 декабря", "+100 ₽"),
            row_fn("Т", "#FFDD2D", "Виктория М.", "Переводы", "+100 ₽", True, date_label="7 декабря, 19:04", custom_avatar=_t_avatar()),
        ])
    else:
        history_rows.extend([
            date_hdr("Сегодня", "-36 ₽"),
            row_fn("O", "#2563EB", "Себе в другой банк", "Переводы", "-36 ₽", False, date_label="Сегодня, 13:13", custom_avatar=_ozon_avatar()),
            date_hdr("Вчера", "-500 ₽"),
            row_fn("Т", "#FFDD2D", "Снятие в банкомате Т-Банк", "Наличные", "-500 ₽", False, date_label="Вчера, 16:10", custom_avatar=_t_avatar()),
            date_hdr("9 декабря", "-2 300 ₽"),
            row_fn("Т", "#FFDD2D", "Людмила Р.", "Переводы", "-300 ₽", False, date_label="9 декабря, 12:05", custom_avatar=_t_avatar()),
            row_fn("Т", "#FFDD2D", "Людмила Р.", "Переводы", "-2 000 ₽", False, date_label="9 декабря, 10:42", custom_avatar=_t_avatar()),
            date_hdr("8 декабря", "-1 318 ₽"),
            row_fn("Т", "#FFDD2D", "Людмила Р.", "Переводы", "-1 000 ₽", False, date_label="8 декабря, 21:15", custom_avatar=_t_avatar()),
            row_fn("F", "#2563EB", "FunPay", "Цифровые товары", "-318,01 ₽", False, date_label="8 декабря, 14:50"),
            date_hdr("27 ноября", "-281 ₽"),
            row_fn("F", "#2563EB", "FunPay", "Цифровые товары", "-281,06 ₽", False, date_label="27 ноября, 19:30"),
            date_hdr("25 ноября", "-140 ₽"),
            row_fn("М", "#DC2626", "Магнит", "Супермаркеты", "-139,95 ₽", False, date_label="25 ноября, 18:12"),
            row_fn("G", "#111827", "GearUP", "Цифровые товары", "-299 ₽", False, date_label="25 ноября, 11:05"),
        ])

    return [
        header_block,
        ft.Container(alignment=ft.alignment.center, padding=ft.padding.symmetric(vertical=4), content=_donut_widget(is_spent)),
        period_bar,
        chips_row,
        *history_rows,
    ]
