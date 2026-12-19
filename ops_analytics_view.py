import math
import flet as ft
import flet.canvas as cv

PALETTE = ["#4FC3F7", "#4DD0E1", "#F48FB1", "#FFDD2D", "#A78BFA", "#4ADE80"]

def _t_avatar():
    return ft.CircleAvatar(
        radius=20, bgcolor="#FFDD2D",
        content=ft.Text("Т", size=17, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
    )

def _build_dynamic_donut(segments: list, total_val: float):
    if not segments or total_val <= 0:
        shapes = [
            cv.Arc(
                x=18, y=18, width=144, height=144,
                start_angle=0, sweep_angle=2 * math.pi, use_center=False,
                paint=ft.Paint(color="#2C2C2E", stroke_width=24, style=ft.PaintingStyle.STROKE),
            )
        ]
        overlays = [
            ft.Container(top=10, left=81, content=ft.Icon(ft.Icons.SWAP_HORIZ, size=16, color=ft.Colors.GREY_600)),
            ft.Container(bottom=0, left=76, content=ft.Text("0%", size=11, color=ft.Colors.GREY_400)),
        ]
        return ft.Stack(width=180, height=185, controls=[cv.Canvas(shapes, width=180, height=180), *overlays])

    shapes = []
    overlays = []
    start = -math.pi / 2
    gap = 0.04 if len(segments) > 1 else 0.0

    for seg in segments:
        frac = seg["val"] / total_val
        sweep = max(0.08, 2 * math.pi * frac - gap)
        shapes.append(
            cv.Arc(
                x=18, y=18, width=144, height=144,
                start_angle=start + gap / 2,
                sweep_angle=sweep,
                use_center=False,
                paint=ft.Paint(color=seg["color"], stroke_width=24, style=ft.PaintingStyle.STROKE),
            )
        )
        mid_angle = start + (2 * math.pi * frac) / 2
        pct = max(1, round(frac * 100))
        if pct >= 6:
            lx = 90 + 84 * math.cos(mid_angle) - 12
            ly = 90 + 84 * math.sin(mid_angle) - 8
            overlays.append(
                ft.Container(
                    left=max(0, min(152, lx)),
                    top=max(0, min(168, ly)),
                    content=ft.Text(f"{pct}%", size=10, weight=ft.FontWeight.W_600, color=ft.Colors.GREY_300),
                )
            )
        start += 2 * math.pi * frac

    return ft.Stack(width=180, height=185, controls=[cv.Canvas(shapes, width=180, height=180), *overlays])

def build_analytics_section(data, is_spent: bool, row_fn, notify):
    custom_items = [h for h in data.get("custom_history", []) if h.get("is_plus") != is_spent]
    total_val = sum(float(h.get("val", 0)) for h in custom_items)
    total_int = int(round(total_val))
    total_str = f"{total_int:,} ₽".replace(",", " ")

    grouped = {}
    for h in custom_items:
        raw_t = h.get("title", "Переводы")
        label = raw_t.replace("Перевод: ", "").replace("Перевод себе: ", "")
        if label == "Пополнение":
            label = "Пополнения"
        grouped[label] = grouped.get(label, 0.0) + float(h.get("val", 0))

    sorted_groups = sorted(grouped.items(), key=lambda x: x[1], reverse=True)
    segments = [
        {"name": nm, "val": val, "color": PALETTE[idx % len(PALETTE)]}
        for idx, (nm, val) in enumerate(sorted_groups)
    ]

    header_block = ft.Column([
        ft.Row([
            ft.Text(total_str, size=32, weight=ft.FontWeight.BOLD),
            ft.Container(
                bgcolor="#262628", padding=ft.padding.symmetric(horizontal=8, vertical=3), border_radius=12,
                content=ft.Text("0 ₽", size=11, color=ft.Colors.GREY_400),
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

    if segments:
        chips_list = [
            ft.Container(
                bgcolor="#1E1E1E", padding=ft.padding.symmetric(horizontal=10, vertical=7), border_radius=16,
                ink=True, on_click=lambda e, s=seg: notify(f"{s['name']}: {int(round(s['val'])):,} ₽".replace(",", " ")),
                content=ft.Row([
                    ft.CircleAvatar(radius=9, bgcolor=seg["color"], content=ft.Icon(ft.Icons.SWAP_HORIZ, size=11, color=ft.Colors.BLACK)),
                    ft.Text(f"{seg['name']} {int(round(seg['val'])):,} ₽".replace(",", " "), size=12, weight=ft.FontWeight.W_500),
                ], tight=True, spacing=6),
            )
            for seg in segments
        ]
    else:
        chips_list = [
            ft.Container(
                bgcolor="#1E1E1E", padding=ft.padding.symmetric(horizontal=10, vertical=7), border_radius=16,
                content=ft.Row([
                    ft.CircleAvatar(radius=9, bgcolor="#4FC3F7", content=ft.Icon(ft.Icons.SWAP_HORIZ, size=11, color=ft.Colors.BLACK)),
                    ft.Text("Переводы 0 ₽", size=12, weight=ft.FontWeight.W_500),
                ], tight=True, spacing=6),
            )
        ]

    chips_row = ft.Row(chips_list, wrap=True, spacing=8, run_spacing=8)

    history_rows = []
    if custom_items:
        history_rows.append(
            ft.Container(
                padding=ft.padding.only(top=8, bottom=2),
                content=ft.Row([
                    ft.Text("Недавние", size=18, weight=ft.FontWeight.BOLD),
                    ft.Text(f"-{total_str}" if is_spent else f"+{total_str}", size=13, color=ft.Colors.GREY_400),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            )
        )
        for h in custom_items:
            history_rows.append(row_fn("Т", "#FFDD2D", h["title"], "Переводы", h["amount"], h["is_plus"], ts=h.get("ts"), custom_avatar=_t_avatar()))
    else:
        history_rows.append(
            ft.Container(
                padding=ft.padding.symmetric(vertical=24),
                alignment=ft.alignment.center,
                content=ft.Text("Нет операций за выбранный период", size=13, color=ft.Colors.GREY_500),
            )
        )

    return [
        header_block,
        ft.Container(alignment=ft.alignment.center, padding=ft.padding.symmetric(vertical=4), content=_build_dynamic_donut(segments, total_val)),
        period_bar,
        chips_row,
        *history_rows,
    ]
