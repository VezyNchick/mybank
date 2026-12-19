import json
import os

STORAGE_DIR = os.getenv("FLET_APP_STORAGE_DATA") or os.path.dirname(os.path.abspath(__file__))
os.makedirs(STORAGE_DIR, exist_ok=True)
DATA_FILE = os.path.join(STORAGE_DIR, "bank_data.json")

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
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return json.loads(json.dumps(DEFAULT_DATA))

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
