import flet as ft
from amount_view import fmt_money
from kvitanciya_view import build_kvitanciya_view

def _badge_avatar(main_content, bg_color: str):
    return ft.Stack(
        width=68, height=68,
        controls=[
            ft.CircleAvatar(radius=34, bgcolor=bg_color, content=main_content),
            ft.Container(
                right=0, bottom=0, width=22, height=22, border_radius=11,
                bgcolor="#22C55E", border=ft.border.all(2, "#121212"), alignment=ft.alignment.center,
                content=ft.Icon(ft.Icons.CHECK, size=14, color=ft.Colors.BLACK),
            ),
        ],
    )

def _balance_row(title: str, old_s: str, new_s: str):
    return ft.Row([
        ft.CircleAvatar(radius=18, bgcolor="#3B82F6", content=ft.Text("₽", weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)),
        ft.Column([
            ft.Text(title, size=14, weight=ft.FontWeight.W_500),
            ft.Row([
                ft.Text(old_s, size=13, color=ft.Colors.GREY_500, style=ft.TextStyle(decoration=ft.TextDecoration.LINE_THROUGH)),
                ft.Icon(ft.Icons.ARROW_FORWARD, size=14, color=ft.Colors.GREY_400),
                ft.Text(new_s, size=13, color=ft.Colors.GREY_300),
            ], spacing=4),
        ], spacing=2),
    ], spacing=12)

def build_receipt_view(data, label: str, amount: float, is_topup: bool, old_bal: float, new_bal: float, on_done, notify):
    is_between = label == "Перевод между счетами"
    recipient = label.replace("Перевод: ", "").replace("Перевод себе: ", "")
    old_str, new_str = fmt_money(old_bal), fmt_money(new_bal)

    if is_between:
        avatar = _badge_avatar(ft.Icon(ft.Icons.SWAP_HORIZ, size=34, color=ft.Colors.GREY_400), "#2C2C2E")
        title_block = ft.Column([
            ft.Text("Сбор на подарок", size=16, color=ft.Colors.GREY_300),
            ft.Text(f"+{fmt_money(amount)}", size=36, weight=ft.FontWeight.BOLD),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6)
        badge_txt, p_title, p_sub, p_btn = "★ Выгодно", "Связь за 136 ₽ в месяц", "Оформите симку и перенесите номер в Мобайл", "Оформить"
        details_card = ft.Container(
            bgcolor="#1E1E1E", padding=16, border_radius=20,
            content=ft.Column([
                ft.Text("Перевод", size=18, weight=ft.FontWeight.BOLD),
                ft.Container(height=4),
                _balance_row("С Black", old_str, new_str),
                ft.Container(height=6),
                _balance_row("На Сбор на подарок", "0 ₽", fmt_money(amount)),
            ], spacing=6),
        )
    else:
        if "Озон" in recipient:
            av_content = ft.Column([ft.Text("ozon", size=14, weight=ft.FontWeight.BOLD), ft.Text("банк", size=13, weight=ft.FontWeight.BOLD)], spacing=0, alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
            av_bg, sub_name = "#2563EB", "Аноним"
        elif "Альфа" in recipient:
            av_content, av_bg, sub_name = ft.Text("А", size=28, weight=ft.FontWeight.BOLD), "#DC2626", f"{data.get('name', 'Роман')} Р."
        elif "Вайлдберриз" in recipient:
            av_content, av_bg, sub_name = ft.Text("wb", size=24, weight=ft.FontWeight.BOLD), "#9333EA", "Аноним"
        elif is_topup:
            av_content, av_bg, sub_name = ft.Text("₽", size=28, weight=ft.FontWeight.BOLD), "#2563EB", "Пополнение Black"
        else:
            av_content, av_bg, sub_name = ft.Text(recipient[:1].upper(), size=26, weight=ft.FontWeight.BOLD), "#2563EB", recipient

        avatar = _badge_avatar(av_content, av_bg)
        sign_str = "+" if is_topup else "–"
        title_block = ft.Column([
            ft.Text(sub_name, size=16, weight=ft.FontWeight.W_500),
            ft.Text(data.get("phone", "+7 914 904-37-03"), size=13, color=ft.Colors.GREY_400),
            ft.Container(height=2),
            ft.Text(f"{sign_str}{fmt_money(amount)}", size=36, weight=ft.FontWeight.BOLD),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=3)
        badge_txt, p_title, p_sub, p_btn = "★ Рекомендуем", "Закупайтесь продуктами онлайн", "В Супермаркетах с кэшбэком 15%", "Попробовать"
        details_card = ft.Container(
            bgcolor="#1E1E1E", padding=16, border_radius=20,
            content=ft.Column([
                ft.Row([
                    ft.Text("Пополнение счета" if is_topup else "Перевод со счета", size=18, weight=ft.FontWeight.BOLD),
                    ft.Row([ft.Icon(ft.Icons.CHANGE_HISTORY, size=16, color=ft.Colors.AMBER_400), ft.Text("сбп", size=13, weight=ft.FontWeight.BOLD)], spacing=2),
                ], spacing=8),
                ft.Container(height=4),
                _balance_row("Black", old_str, new_str),
            ], spacing=6),
        )

    promo_card = ft.Container(
        bgcolor="#1E1E1E", padding=16, border_radius=20,
        content=ft.Column([
            ft.Container(bgcolor="#14532D", padding=ft.padding.symmetric(horizontal=8, vertical=3), border_radius=8, content=ft.Text(badge_txt, size=11, weight=ft.FontWeight.BOLD, color="#4ADE80")),
            ft.Text(p_title, size=16, weight=ft.FontWeight.BOLD),
            ft.Text(p_sub, size=13, color=ft.Colors.GREY_400),
            ft.Container(height=4),
            ft.ElevatedButton(p_btn, bgcolor="#2C2C2E", color=ft.Colors.BLUE_300, width=340, height=42, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)), on_click=lambda e: notify(p_title)),
        ], spacing=6),
    )

    def open_kvitanciya(e):
        pg = e.page
        pg.controls.clear()
        pg.add(build_kvitanciya_view(
            data=data,
            label=label,
            amount=amount,
            is_topup=is_topup,
            on_back=lambda: (pg.controls.clear(), pg.add(receipt_root), pg.update()),
            notify=notify,
        ))
        pg.update()

    receipt_btn = ft.Container(
        ink=True, on_click=open_kvitanciya, width=92, height=72, bgcolor="#1C2434", border_radius=16, alignment=ft.alignment.center,
        content=ft.Column([ft.Icon(ft.Icons.RECEIPT, size=24, color=ft.Colors.BLUE_400), ft.Text("Квитанция", size=12, color=ft.Colors.BLUE_300)], horizontal_alignment=ft.CrossAxisAlignment.CENTER, alignment=ft.MainAxisAlignment.CENTER, spacing=4),
    )

    done_btn = ft.ElevatedButton("Готово", bgcolor=ft.Colors.AMBER_400, color=ft.Colors.BLACK, width=360, height=52, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=16)), on_click=lambda e: on_done())

    receipt_root = ft.Column([
        ft.Container(padding=ft.padding.only(left=6, top=8), content=ft.Row([ft.IconButton(ft.Icons.CLOSE, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_done())])),
        ft.Container(expand=True, padding=ft.padding.symmetric(horizontal=16), content=ft.Column([avatar, title_block, receipt_btn, ft.Container(height=4), promo_card, details_card], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10, scroll=ft.ScrollMode.AUTO)),
        ft.Container(padding=16, content=done_btn),
    ], expand=True, spacing=0)

    return receipt_root
