import time
import flet as ft
from storage import load_data, save_data, bind_page
from screens_docs import build_doc_screen, build_profile_view
from home_screen import build_home_view
from card_screen import build_card_screen
from tab_payments_city import build_payments_view, build_city_view
from tab_chat_showcase import build_chat_view, build_showcase_view
from settings_screen import build_settings_view
from certs_screen import build_certs_view
from security_screen import build_security_view
from subs_screen import build_subs_view
from actions_part1 import build_topup_sheet, build_scanner_view, build_transfer_view, build_nfc_view
from actions_part2 import build_to_self_view, build_edit_actions_view
from ops_screen import build_ops_view
from cashback_screen import build_cashback_view
from extra_screens import build_pin_screen, build_search_screen
from referral_view import build_referral_screen
from amount_view import build_amount_view
from receipt_view import build_receipt_view

def main(page: ft.Page):
    page.title = "Т-Банк"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#121212"
    page.window.width = 390
    page.window.height = 844
    page.padding = 0
    bind_page(page)
    data = load_data()
    current_tab = 0

    def notify(text):
        if text in ("Кэшбэк и бонусы", "Кэшбэк"):
            open_cashback_view()
            return
        page.set_clipboard(str(text))
        sb = ft.SnackBar(ft.Text(str(text)), duration=1200)
        page.open(sb)

    def open_ops_view():
        page.controls.clear()
        page.add(build_ops_view(data, lambda: render_tab(0), notify))
        page.update()

    def open_cashback_view():
        page.controls.clear()
        page.add(build_cashback_view(lambda: render_tab(0), notify))
        page.update()

    def open_search_view():
        page.controls.clear()
        page.add(build_search_screen(lambda: render_tab(0), handle_action, notify))
        page.update()

    def open_referral_view():
        page.controls.clear()
        page.add(build_referral_screen(lambda: render_tab(0), notify))
        page.update()

    def execute_operation(label, val, is_topup):
        old_bal = float(data["balance"])
        if "custom_history" not in data:
            data["custom_history"] = []
        hist = data["custom_history"]

        if is_topup:
            new_bal = round(old_bal + val, 2)
            data["balance"] = new_bal
            hist.insert(0, {"title": "Пополнение", "amount": f"+{val:g} ₽", "is_plus": True, "ts": time.time(), "val": val})
        else:
            new_bal = round(old_bal - val, 2)
            data["balance"] = new_bal
            data["spent_month"] = round(data.get("spent_month", 4118) + val, 2)
            hist.insert(0, {"title": label, "amount": f"-{val:g} ₽", "is_plus": False, "ts": time.time(), "val": val})
        save_data(data)

        page.controls.clear()
        page.add(build_receipt_view(
            data=data,
            label=label,
            amount=val,
            is_topup=is_topup,
            old_bal=old_bal,
            new_bal=new_bal,
            on_done=lambda: render_tab(current_tab),
            notify=notify,
        ))
        page.update()

    def open_amount_screen(label):
        page.controls.clear()
        page.add(build_amount_view(
            data=data,
            label=label,
            on_back=lambda: render_tab(current_tab),
            on_execute=execute_operation,
            notify=notify,
        ))
        page.update()

    def handle_action(label):
        if label == "История":
            open_ops_view()
        elif label == "Пополнить":
            build_topup_sheet(page, data, open_amount_screen, notify)
        elif label == "Сканировать":
            page.controls.clear()
            page.add(build_scanner_view(data, lambda: render_tab(0), notify))
            page.update()
        elif label == "Перевести":
            page.controls.clear()
            page.add(build_transfer_view(data, lambda: render_tab(0), open_amount_screen, notify))
            page.update()
        elif label == "NFC Pay":
            page.controls.clear()
            page.add(build_nfc_view(data, lambda: render_tab(0), notify))
            page.update()
        elif label == "Между счетами":
            open_amount_screen("Перевод между счетами")
        elif label == "Себе":
            page.controls.clear()
            page.add(build_to_self_view(data, lambda: render_tab(0), open_amount_screen))
            page.update()
        elif label == "Изменить":
            page.controls.clear()
            page.add(build_edit_actions_view(data, lambda: render_tab(0), notify))
            page.update()
        elif label.startswith("Перевод") or label.startswith("Пополнение"):
            open_amount_screen(label)
        else:
            notify(f"Раздел: {label}")

    def open_card_view():
        page.controls.clear()
        page.add(build_card_screen(page, data, lambda: render_tab(0), handle_action, notify))
        page.update()

    def open_certs_view(from_profile=True):
        page.controls.clear()
        back_fn = (lambda: open_doc_or_profile()) if from_profile else (lambda: render_tab(current_tab))
        page.add(build_certs_view(back_fn, notify))
        page.update()

    def open_security_view(from_profile=True):
        page.controls.clear()
        back_fn = (lambda: open_doc_or_profile()) if from_profile else (lambda: render_tab(current_tab))
        page.add(build_security_view(data, back_fn, notify))
        page.update()

    def open_subs_view():
        page.controls.clear()
        page.add(build_subs_view(open_doc_or_profile, notify))
        page.update()

    def open_doc_or_profile(doc_key=None, open_settings=False):
        page.controls.clear()
        if open_settings:
            page.add(build_settings_view(page, data, open_doc_or_profile, notify))
        elif doc_key:
            page.add(build_doc_screen(page, data, doc_key, open_doc_or_profile, notify))
        else:
            page.add(build_profile_view(
                data, lambda: render_tab(0), open_doc_or_profile,
                lambda: open_doc_or_profile(open_settings=True),
                lambda: open_certs_view(from_profile=True),
                lambda: open_security_view(from_profile=True),
                open_subs_view, notify
            ))
        page.update()

    def render_tab(index):
        nonlocal current_tab
        current_tab = index
        page.controls.clear()
        nav = ft.NavigationBar(
            selected_index=index, bgcolor="#141414", indicator_color="#1E3A8A",
            on_change=lambda e: render_tab(e.control.selected_index),
            destinations=[
                ft.NavigationBarDestination(icon=ft.Icons.SHIELD, label="Главная"),
                ft.NavigationBarDestination(icon=ft.Icons.RADIO_BUTTON_CHECKED, label="Платежи"),
                ft.NavigationBarDestination(icon=ft.Icons.EXPLORE, label="Город"),
                ft.NavigationBarDestination(icon=ft.Icons.CHAT_BUBBLE, label="Чат"),
                ft.NavigationBarDestination(icon=ft.Icons.GRID_VIEW, label="Витрина"),
            ],
        )
        views = [
            lambda: build_home_view(data, open_doc_or_profile, open_card_view, open_search_view, open_referral_view, handle_action, notify),
            lambda: build_payments_view(data, handle_action, notify),
            lambda: build_city_view(notify),
            lambda: build_chat_view(page),
            lambda: build_showcase_view(lambda: open_certs_view(from_profile=False), lambda: open_security_view(from_profile=False), notify),
        ]
        page.add(ft.Column([views[index](), nav], expand=True, spacing=0))
        page.update()

    page.add(build_pin_screen(data, lambda: render_tab(0)))
    page.update()

ft.run(target=main, assets_dir="assets") if hasattr(ft, "run") else ft.app(target=main, assets_dir="assets")
