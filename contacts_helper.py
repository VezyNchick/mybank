import flet as ft
from storage import save_data

DEFAULT_CONTACTS = [
    ("Себе", "+7 914 904-37-03", "С"),
    ("Мама", "+7 908 669-04-51", "М"),
    ("Баба Галя", "+7 950 108-23-60", "БГ"),
    ("Лмпьиир", "+7 950 108-23-60", "Л"),
    ("Амалия", "+7 908 667-21-76", "А"),
    ("Максим", "+7 958 851-08-09", "М"),
    ("Мариана", "+7 983 468-80-39", "М"),
    ("Александр Комп", "+7 999 641-84-95", "А"),
]

def get_all_contacts(data: dict) -> list:
    custom = data.get("custom_contacts", [])
    result = []
    for c in custom:
        name = c.get("name", "Контакт").strip()
        phone = c.get("phone", "").strip()
        parts = name.split()
        initials = (parts[0][0] + parts[1][0]).upper() if len(parts) >= 2 else name[:1].upper()
        result.append((name, phone, initials or "К"))
    result.extend(DEFAULT_CONTACTS)
    return result

def get_phone_by_name(data: dict, name: str) -> str:
    clean = name.replace("Перевод: ", "").replace("Перевод себе: ", "").strip()
    if clean == "Себе" or name.startswith("Перевод себе:"):
        return data.get("phone", "+7 914 904-37-03")
    for nm, ph, _ in get_all_contacts(data):
        if nm.lower() == clean.lower():
            return ph
    extra_map = {
        "Марианна Б.": "+7 983 468-80-39",
        "Виктория М.": "+7 914 882-19-40",
        "Мадина М.": "+7 950 091-44-12",
        "Людмила Р.": "+7 908 645-77-31",
    }
    return extra_map.get(clean, data.get("phone", "+7 914 904-37-03"))

def open_add_contact_dialog(page: ft.Page, data: dict, on_added, notify):
    name_tf = ft.TextField(label="Имя и Фамилия", hint_text="Например: Иван Петров", autofocus=True)
    phone_tf = ft.TextField(label="Номер телефона", hint_text="+7 900 123-45-67", value="+7 ")

    def save_contact(e):
        nm = name_tf.value.strip()
        ph = phone_tf.value.strip()
        if not nm or len(ph) < 5:
            notify("Введите имя и номер телефона")
            return
        custom = data.setdefault("custom_contacts", [])
        custom.insert(0, {"name": nm, "phone": ph})
        save_data(data)
        page.close(dlg)
        notify(f"Контакт «{nm}» добавлен")
        if on_added:
            on_added()

    dlg = ft.AlertDialog(
        bgcolor="#1E1E1E",
        title=ft.Text("Новый контакт", size=18, weight=ft.FontWeight.BOLD),
        content=ft.Column([name_tf, phone_tf], tight=True, spacing=12),
        actions=[
            ft.TextButton("Отмена", on_click=lambda e: page.close(dlg)),
            ft.FilledButton("Добавить", bgcolor="#FFDD2D", color=ft.Colors.BLACK, on_click=save_contact),
        ],
    )
    page.open(dlg)
