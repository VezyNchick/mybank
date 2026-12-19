import time
import flet as ft
from storage import save_data
from op_details_view import build_op_details_view

def clear_recent_ops_helper(data, render_cb):
    now = time.time()
    hist = data.get("custom_history", [])
    kept = []
    removed_spent = 0.0

    for item in hist:
        ts = item.get("ts")
        if ts is None or (now - ts) <= 300:
            if not item.get("is_plus"):
                val = item.get("val")
                if val is None:
                    try:
                        val = float(item["amount"].replace("-", "").replace("₽", "").replace(" ", "").replace(",", "."))
                    except ValueError:
                        val = 0.0
                removed_spent += val
        else:
            kept.append(item)

    data["custom_history"] = kept
    if removed_spent > 0:
        data["spent_month"] = max(4118, round(data.get("spent_month", 4118) - removed_spent, 2))
    save_data(data)
    render_cb()

def make_op_row(data, get_root_fn, notify, letter, bg, title, sub, amount, is_plus=False, note=None, ts=None, date_label="Сегодня, 13:13", custom_avatar=None):
    col_items = [ft.Text(title, size=15, weight=ft.FontWeight.W_500), ft.Text(sub, size=12, color=ft.Colors.GREY_400)]
    if note:
        col_items.append(ft.Container(
            bgcolor="#262628", padding=ft.padding.symmetric(horizontal=10, vertical=4), border_radius=10,
            content=ft.Text(note, size=12, color=ft.Colors.GREY_300),
        ))
    info = {
        "letter": letter, "bg": bg, "title": title, "sub": sub,
        "amount": amount, "is_plus": is_plus, "note": note, "ts": ts, "date_label": date_label,
    }

    def open_det(e):
        pg = e.page
        pg.controls.clear()
        pg.add(build_op_details_view(
            data=data,
            op_info=info,
            on_back=lambda: (pg.controls.clear(), pg.add(get_root_fn()), pg.update()),
            notify=notify,
        ))
        pg.update()

    avatar = custom_avatar if custom_avatar else ft.CircleAvatar(
        content=ft.Text(letter, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK if bg in (ft.Colors.AMBER_400, "#FFDD2D") else ft.Colors.WHITE),
        radius=20, bgcolor=bg,
    )

    return ft.Container(
        ink=True,
        on_click=open_det,
        content=ft.Row([
            avatar,
            ft.Column(col_items, expand=True, spacing=2),
            ft.Column([
                ft.Text(amount, size=15, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_400 if is_plus else ft.Colors.WHITE),
                ft.Text("Дебетовая карта" if "банкомат" in title.lower() or "магнит" in title.lower() else "Black", size=11, color=ft.Colors.GREY_500),
            ], horizontal_alignment=ft.CrossAxisAlignment.END, spacing=1),
        ], spacing=12, vertical_alignment=ft.CrossAxisAlignment.START),
    )
