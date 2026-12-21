import json
import os

STORAGE_DIR = os.getenv("FLET_APP_STORAGE_DATA") or os.path.dirname(os.path.abspath(__file__))
os.makedirs(STORAGE_DIR, exist_ok=True)
DATA_FILE = os.path.join(STORAGE_DIR, "bank_data.json")

_PAGE_REF = [None]

def bind_page(page):
    _PAGE_REF[0] = page

DEFAULT_DATA = {
    "name": "Пользователь",
    "phone": "+7 900 000-00-00",
    "balance": 0,
    "card_last4": "0000",
    "documents": {
        "passport": {
            "title": "Паспорт РФ",
            "color": "#C2185B",
            "icon": "badge",
            "sections": {
                "Основное": {"Серия и номер паспорта": ""},
                "Владелец": {
                    "ФИО": "",
                    "ФИО (латинскими буквами)": "",
                    "Дата рождения": "",
                    "Пол": "",
                },
                "Документ": {
                    "Код подразделения": "",
                    "Кем выдан": "",
                    "Дата выдачи": "",
                },
                "Адрес": {"Адрес регистрации": ""},
            },
        },
        "snils": {
            "title": "СНИЛС",
            "color": "#2E7D32",
            "icon": "shield",
            "sections": {
                "Основное": {"Номер": ""},
                "Владелец": {
                    "ФИО": "",
                    "Дата рождения": "",
                    "Место рождения": "",
                    "Дата регистрации": "",
                },
            },
        },
        "inn": {
            "title": "ИНН",
            "color": "#EF6C00",
            "icon": "shield",
            "sections": {
                "Основное": {"ИНН": ""},
                "Владелец": {
                    "ФИО": "",
                    "Дата рождения": "",
                },
            },
        },
    },
}

def load_data():
    pg = _PAGE_REF[0]
    if pg is not None and getattr(pg, "web", False):
        try:
            raw = pg.client_storage.get("tbank_web_data")
            if raw:
                return json.loads(raw)
        except Exception:
            pass
        return json.loads(json.dumps(DEFAULT_DATA))

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return json.loads(json.dumps(DEFAULT_DATA))

def save_data(data):
    pg = _PAGE_REF[0]
    if pg is not None and getattr(pg, "web", False):
        try:
            pg.client_storage.set("tbank_web_data", json.dumps(data, ensure_ascii=False))
        except Exception:
            pass
        return

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
