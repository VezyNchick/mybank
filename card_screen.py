import flet as ft

def build_card_screen(page, data, on_back, on_action, notify):
    bal_str = f"{data['balance']:,.2f} ₽".replace(",", " ").replace(".", ",")
    last4 = data.get("card_last4", "4266")
    full_card_num = f"2200 7007 8412 {last4}"

    def open_card_details(e):
        cvc_visible = False
        cvc_text = ft.Text("•••", size=15, weight=ft.FontWeight.BOLD)

        def toggle_cvc(ev):
            nonlocal cvc_visible
            cvc_visible = not cvc_visible
            cvc_text.value = "849" if cvc_visible else "•••"
            cvc_text.update()

        def req_row(label, val):
            return ft.Container(
                bgcolor="#262628", padding=12, border_radius=12, ink=True,
                on_click=lambda ev, v=val: notify(v),
                content=ft.Row([
                    ft.Column([
                        ft.Text(label, size=11, color=ft.Colors.GREY_400),
                        ft.Text(val, size=14, weight=ft.FontWeight.W_500),
                    ], expand=True, spacing=2),
                    ft.Icon(ft.Icons.COPY, size=16, color=ft.Colors.GREY_500),
                ]),
            )

        def setting_switch(title, default_val=True):
            return ft.Row([
                ft.Text(title, size=14, expand=True),
                ft.Switch(value=default_val, active_color="#FFDD2D"),
            ])

        bs = ft.BottomSheet(
            bgcolor="#1C1C1E",
            content=ft.Container(
                padding=20, height=580,
                content=ft.Column([
                    ft.Row([
                        ft.Text("Реквизиты и настройки", size=18, weight=ft.FontWeight.BOLD),
                        ft.IconButton(ft.Icons.CLOSE, icon_color=ft.Colors.GREY_400, on_click=lambda ev: page.close(bs)),
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.Text("Данные карты", size=14, color=ft.Colors.GREY_400, weight=ft.FontWeight.BOLD),
                    req_row("Номер карты", full_card_num),
                    ft.Row([
                        ft.Container(expand=True, content=req_row("Срок действия", "12/29")),
                        ft.Container(
                            bgcolor="#262628", padding=12, border_radius=12, width=130, ink=True,
                            on_click=toggle_cvc,
                            content=ft.Row([
                                ft.Column([ft.Text("CVC / CVV", size=11, color=ft.Colors.GREY_400), cvc_text], expand=True, spacing=2),
                                ft.Icon(ft.Icons.VISIBILITY, size=18, color=ft.Colors.BLUE_300),
                            ]),
                        ),
                    ], spacing=10),
                    req_row("Держатель карты", "ROMAN ROSLYAKOV"),
                    ft.Container(height=4),
                    ft.Text("Реквизиты счёта", size=14, color=ft.Colors.GREY_400, weight=ft.FontWeight.BOLD),
                    req_row("Номер счёта", "40817810900048291045"),
                    req_row("БИК банка", "044525974"),
                    req_row("Корр. счёт", "30101810145250000974"),
                    ft.Container(height=4),
                    ft.Text("Настройки карты", size=14, color=ft.Colors.GREY_400, weight=ft.FontWeight.BOLD),
                    setting_switch("Оплата в интернете", True),
                    setting_switch("Бесконтактная оплата / NFC", True),
                    setting_switch("Снятие наличных", True),
                    ft.Row([
                        ft.ElevatedButton("Сменить ПИН", bgcolor="#2C2C2E", color=ft.Colors.BLUE_300, expand=True, on_click=lambda ev: notify("Смена ПИН-кода карты")),
                        ft.ElevatedButton("Заморозить", bgcolor="#3B181A", color=ft.Colors.RED_300, expand=True, on_click=lambda ev: notify("Карта временно заморожена")),
                    ], spacing=10),
                ], spacing=10, scroll=ft.ScrollMode.AUTO),
            ),
        )
        page.open(bs)

    top_bar = ft.Row([
        ft.IconButton(ft.Icons.ARROW_BACK, icon_color=ft.Colors.BLUE_300, on_click=lambda e: on_back()),
        ft.Column([
            ft.Text("Black", size=14, weight=ft.FontWeight.BOLD),
            ft.Text(bal_str, size=11, color=ft.Colors.GREY_400),
        ], spacing=0),
    ], spacing=4)

    big_card = ft.Container(
        width=260, height=150, border_radius=20, bgcolor="#222224", ink=True,
        on_click=open_card_details,
        content=ft.Row([
            ft.Container(
                padding=16, expand=True,
                content=ft.Column([
                    ft.Row([
                        ft.Text("Реквизиты", size=10, color=ft.Colors.GREY_500),
                        ft.Icon(ft.Icons.INFO_OUTLINE, size=12, color=ft.Colors.GREY_500),
                    ], spacing=4),
                    ft.Container(expand=True),
                    ft.Text(f"•{last4}", size=14, color=ft.Colors.GREY_300),
                ]),
            ),
            ft.Container(
                width=95, height=150, bgcolor="#E5E5EA",
                border_radius=ft.border_radius.only(top_left=36, bottom_left=16),
                padding=12,
                content=ft.Column([
                    ft.Icon(ft.Icons.SHIELD_MOON, size=54, color="#1C1C1E"),
                    ft.Container(expand=True),
                    ft.Container(
                        bgcolor="#1C1C1E", padding=ft.padding.symmetric(horizontal=8, vertical=3), border_radius=6,
                        content=ft.Text("МИР", size=11, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                    ),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            ),
        ], spacing=0),
    )

    extra_acc_btn = ft.Container(
        bgcolor="#262628", padding=ft.padding.symmetric(horizontal=14, vertical=6), border_radius=16, ink=True,
        on_click=lambda e: notify("Запасной счет"),
        content=ft.Row([
            ft.Icon(ft.Icons.ADD_CIRCLE, size=16, color=ft.Colors.BLUE_300),
            ft.Text("Запасной счет", size=12, weight=ft.FontWeight.W_500),
        ], tight=True, spacing=6),
    )
    actions_row = ft.Row([
        ft.Column([
            ft.Container(
                content=ft.Icon(ic, size=24, color=ft.Colors.WHITE),
                width=56, height=56, border_radius=28, bgcolor="#262628", alignment=ft.alignment.center,
                ink=True, on_click=lambda e, l=lb: on_action(l),
            ),
            ft.Text(lb, size=12, color=ft.Colors.GREY_300),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6)
        for ic, lb in [(ft.Icons.ADD, "Пополнить"), (ft.Icons.ARROW_DOWNWARD, "Оплатить"), (ft.Icons.ARROW_FORWARD, "Перевести")]
    ], alignment=ft.MainAxisAlignment.SPACE_EVENLY)

    promo_banner = ft.Container(
        border_radius=18, padding=16, ink=True, on_click=lambda e: notify("Акция: Турпоезд"),
        gradient=ft.LinearGradient(begin=ft.alignment.center_left, end=ft.alignment.center_right, colors=["#DCE7F5", "#93B4D8"]),
        content=ft.Row([
            ft.Column([
                ft.Text("В новогодние каникулы\nна турпоезде", size=14, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
                ft.Text("С кэшбэком до 1 200 ₽", size=12, color="#1E293B"),
            ], expand=True, spacing=4),
            ft.Icon(ft.Icons.TRAIN, size=40, color="#1E3A8A"),
        ]),
    )

    cashback_box = ft.Container(
        bgcolor="#1E1E1E", padding=16, border_radius=18, ink=True, on_click=lambda e: notify("Кэшбэк"),
        content=ft.Row([
            ft.Column([
                ft.Text("Кэшбэк", size=16, weight=ft.FontWeight.BOLD),
                ft.Text("Зачислим 21 декабря", size=13, color=ft.Colors.GREY_400),
            ], expand=True, spacing=3),
            ft.Container(
                bgcolor="#2C2C2E", padding=ft.padding.symmetric(horizontal=10, vertical=4), border_radius=12,
                content=ft.Row([
                    ft.Icon(ft.Icons.WORKSPACE_PREMIUM, size=13, color=ft.Colors.GREY_300),
                    ft.Text(f"{data.get('bonuses', 4)} ₽", size=12, weight=ft.FontWeight.BOLD),
                ], tight=True, spacing=4),
            ),
        ]),
    )

    def mini_bar(h, color, ic):
        return ft.Container(
            width=26, height=h, bgcolor=color, border_radius=8, alignment=ft.alignment.bottom_center, padding=4,
            content=ft.Icon(ic, size=13, color=ft.Colors.BLACK),
        )

    ops_box = ft.Container(
        bgcolor="#1E1E1E", padding=16, border_radius=18, ink=True, on_click=lambda e: on_action("История"),
        content=ft.Row([
            ft.Column([
                ft.Text("Операции", size=16, weight=ft.FontWeight.BOLD),
                ft.Text(f"Траты в декабре {data.get('spent_month', 4118):,} ₽".replace(",", " "), size=13, color=ft.Colors.GREY_400),
            ], expand=True, spacing=3),
            ft.Row([
                mini_bar(34, "#D946EF", ft.Icons.SHOPPING_BAG),
                mini_bar(28, "#38BDF8", ft.Icons.LOCAL_CAFE),
                mini_bar(44, "#22D3EE", ft.Icons.SWAP_HORIZ),
            ], vertical_alignment=ft.CrossAxisAlignment.END, spacing=6),
        ]),
    )

    def bonus_tile(title, icons_list):
        return ft.Container(
            width=125, height=130, bgcolor="#262628", border_radius=16, padding=12, ink=True,
            on_click=lambda e: notify(title),
            content=ft.Column([
                ft.Text(title, size=13, weight=ft.FontWeight.W_500),
                ft.Container(expand=True),
                ft.Row([ft.CircleAvatar(content=ft.Icon(ic, size=14, color=ft.Colors.WHITE), radius=14, bgcolor=bg) for ic, bg in icons_list], spacing=4),
            ]),
        )

    bonuses_section = ft.Container(
        bgcolor="#1E1E1E", padding=16, border_radius=18,
        content=ft.Column([
            ft.Row([ft.Text("Бонусы по Black", size=16, weight=ft.FontWeight.BOLD), ft.Text("Все", size=13, color=ft.Colors.BLUE_300)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Row([
                bonus_tile("Кэшбэк\nдо 30%", [(ft.Icons.STORE, "#B91C1C"), (ft.Icons.ADD, "#DB2777"), (ft.Icons.LOCAL_CAFE, "#15803D")]),
                bonus_tile("Повышенный\nкэшбэк\nв декабре", [(ft.Icons.SHOPPING_BAG, "#6D28D9"), (ft.Icons.FASTFOOD, "#EA580C"), (ft.Icons.LOCAL_GROCERY_STORE, "#0284C7")]),
                bonus_tile("Кэшбэк\nдо 15%\nза путеш.", [(ft.Icons.FLIGHT, "#2563EB")]),
            ], scroll=ft.ScrollMode.AUTO, spacing=10),
        ], spacing=12),
    )

    autofill_box = ft.Container(
        bgcolor="#1E1E1E", padding=16, border_radius=18,
        content=ft.Row([
            ft.Column([ft.Text("Автопополнение", size=15, weight=ft.FontWeight.BOLD), ft.Text("Black всегда будет в плюсе", size=12, color=ft.Colors.GREY_400)], expand=True, spacing=2),
            ft.ElevatedButton("Настроить", bgcolor="#2C2C2E", color=ft.Colors.BLUE_300, on_click=lambda e: notify("Настройка автопополнения")),
        ]),
    )

    def income_tile(label, ic):
        return ft.Container(
            bgcolor="#262628", border_radius=14, padding=12, expand=True, height=95, ink=True, on_click=lambda e: notify(label),
            content=ft.Column([
                ft.Icon(ic, color=ft.Colors.BLUE_300, size=24),
                ft.Container(expand=True),
                ft.Text(label, size=12),
            ]),
        )

    receive_section = ft.Container(
        bgcolor="#1E1E1E", padding=16, border_radius=18,
        content=ft.Column([
            ft.Text("Получать деньги на Black", size=16, weight=ft.FontWeight.BOLD),
            ft.Row([
                income_tile("Зарплата", ft.Icons.CREDIT_CARD),
                income_tile("Выплаты", ft.Icons.RECEIPT),
                income_tile("Пособие\nна ребенка", ft.Icons.CHILD_FRIENDLY),
            ], spacing=8),
        ], spacing=12),
    )

    where_section = ft.Container(
        bgcolor="#1E1E1E", padding=16, border_radius=18,
        content=ft.Column([
            ft.Text("Куда зачислять", size=16, weight=ft.FontWeight.BOLD),
            ft.Row([ft.Text("Кэшбэк", size=14), ft.Text("на Black >", size=14, color=ft.Colors.GREY_400)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Row([
                ft.CircleAvatar(content=ft.Icon(ft.Icons.FAVORITE, size=16, color=ft.Colors.RED_400), radius=16, bgcolor=ft.Colors.AMBER_400),
                ft.Text("Переводите кэшбэк\nна благотворительность", size=12, color=ft.Colors.GREY_400, expand=True),
                ft.Icon(ft.Icons.HELP_OUTLINE, size=18, color=ft.Colors.GREY_500),
            ], spacing=10),
        ], spacing=12),
    )

    return ft.Column([
        ft.Container(padding=ft.padding.only(left=6, right=16, top=6), content=top_bar),
        ft.Container(
            padding=ft.padding.only(left=16, right=16, bottom=20),
            expand=True,
            content=ft.Column([
                ft.Column([
                    big_card,
                    ft.Container(height=6),
                    ft.Row([ft.Text("Black", size=15, weight=ft.FontWeight.BOLD), ft.Icon(ft.Icons.EDIT, size=13, color=ft.Colors.GREY_400)], alignment=ft.MainAxisAlignment.CENTER, spacing=4),
                    ft.Text(bal_str, size=34, weight=ft.FontWeight.BOLD),
                    extra_acc_btn,
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, width=390, spacing=4),
                actions_row,
                promo_banner,
                cashback_box,
                ops_box,
                bonuses_section,
                autofill_box,
                receive_section,
                where_section,
            ], spacing=14, scroll=ft.ScrollMode.AUTO),
        ),
    ], expand=True, spacing=0)

