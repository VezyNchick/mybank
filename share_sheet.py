import flet as ft
from storage import load_data

def _share_item(avatar_widget, badge_text: str, badge_bg: str, label: str, on_pick):
    return ft.Container(
        width=66,
        ink=True,
        on_click=lambda e: on_pick(label.replace("\n", " ")),
        content=ft.Column([
            ft.Stack([
                avatar_widget,
                ft.Container(
                    right=0, bottom=0, width=18, height=18, border_radius=9, bgcolor=badge_bg,
                    border=ft.border.all(1.5, "#1C1C1E"), alignment=ft.alignment.center,
                    content=ft.Text(badge_text, size=9, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                ),
            ], width=52, height=52),
            ft.Text(label, size=11, color=ft.Colors.GREY_300, text_align=ft.TextAlign.CENTER, max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5),
    )

def _app_item(icon_box, label: str, on_pick):
    return ft.Container(
        width=66,
        ink=True,
        on_click=lambda e: on_pick(label.replace("\n", " ")),
        content=ft.Column([
            icon_box,
            ft.Text(label, size=11, color=ft.Colors.GREY_300, text_align=ft.TextAlign.CENTER, max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5),
    )

def open_share_sheet(page: ft.Page, title_text: str, subtitle_text: str, is_pdf: bool, notify):
    def finish_share(target_name: str):
        page.close(bs)
        notify(f"Отправлено ({target_name}): {title_text}")

    preview_icon = ft.Container(
        width=42, height=42, border_radius=10,
        bgcolor="#DC2626" if is_pdf else "#2563EB",
        alignment=ft.alignment.center,
        content=ft.Icon(ft.Icons.PICTURE_AS_PDF if is_pdf else ft.Icons.LINK, size=24, color=ft.Colors.WHITE),
    )

    preview_texts = [ft.Text(title_text, size=15, weight=ft.FontWeight.W_500, color=ft.Colors.WHITE, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS)]
    if subtitle_text:
        preview_texts.append(ft.Text(subtitle_text, size=12, color=ft.Colors.GREY_400, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS))

    preview_card = ft.Container(
        bgcolor="#2C2C2E", border_radius=16, padding=14,
        content=ft.Row([
            preview_icon,
            ft.Column(preview_texts, expand=True, spacing=2),
            ft.IconButton(ft.Icons.COPY, icon_size=18, icon_color=ft.Colors.GREY_400, on_click=lambda e: finish_share("Буфер обмена")),
        ], spacing=12),
    )

    data = load_data()
    custom_contacts = data.get("custom_contacts", [])
    colors = ["#78716C", "#92400E", "#0284C7", "#16A34A", "#9333EA"]

    share_targets = []
    for idx, c in enumerate(custom_contacts):
        nm = c.get("name", "Контакт").strip()
        short_nm = nm.split()[0] if len(nm) > 10 else nm
        initial = nm[:1].upper() if nm else "К"
        bg_c = colors[idx % len(colors)]
        share_targets.append(
            _share_item(
                ft.CircleAvatar(radius=25, bgcolor=bg_c, content=ft.Text(initial, size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)),
                "✈", "#0284C7", short_nm, finish_share,
            )
        )

    share_targets.extend([
        _share_item(ft.CircleAvatar(radius=25, bgcolor="#2563EB", content=ft.Icon(ft.Icons.BOOKMARK, color=ft.Colors.WHITE, size=24)), "✈", "#0284C7", "Избранное", finish_share),
        _share_item(ft.CircleAvatar(radius=25, bgcolor="#3B82F6", content=ft.Icon(ft.Icons.ADD_CIRCLE_OUTLINE, color=ft.Colors.WHITE, size=26)), "O", "#111827", "Поделиться\nв истор...", finish_share),
        _share_item(ft.CircleAvatar(radius=25, bgcolor="#E5E7EB", content=ft.Icon(ft.Icons.EDIT, color="#2563EB", size=22)), "VK", "#2563EB", "Новый\nпост", finish_share),
    ])

    contacts_row = ft.Row(share_targets, scroll=ft.ScrollMode.AUTO, spacing=8)

    apps_row = ft.Row([
        _app_item(ft.Container(width=52, height=52, border_radius=26, bgcolor="#2563EB", alignment=ft.alignment.center, content=ft.Icon(ft.Icons.NEAR_ME, color=ft.Colors.WHITE, size=26)), "Быстрая\nотправка", finish_share),
        _app_item(ft.Container(width=52, height=52, border_radius=26, bgcolor="#F3F4F6", alignment=ft.alignment.center, content=ft.Container(width=26, height=26, bgcolor="#111827", border_radius=6, alignment=ft.alignment.center, content=ft.Text("T", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=14))), "Т-Банк\nОтправит...", finish_share),
        _app_item(ft.Container(width=52, height=52, border_radius=26, bgcolor="#111827", alignment=ft.alignment.center, content=ft.Icon(ft.Icons.RADIO_BUTTON_UNCHECKED, color=ft.Colors.WHITE, size=28)), "MAX", finish_share),
        _app_item(ft.Container(width=52, height=52, border_radius=26, bgcolor="#2563EB", alignment=ft.alignment.center, content=ft.Icon(ft.Icons.CHAT_BUBBLE, color=ft.Colors.WHITE, size=24)), "Сообщени\nя", finish_share),
    ], scroll=ft.ScrollMode.AUTO, spacing=10)

    bs = ft.BottomSheet(
        bgcolor="#1C1C1E",
        content=ft.Container(
            padding=ft.padding.only(left=16, right=16, top=16, bottom=22),
            content=ft.Column([
                ft.Text("1 элемент", size=16, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                preview_card,
                ft.Container(height=4),
                contacts_row,
                ft.Divider(height=12, color="#2C2C2E"),
                apps_row,
            ], tight=True, spacing=12),
        ),
    )
    page.open(bs)
