import json
import os

STORAGE_DIR = os.getenv("FLET_APP_STORAGE_DATA") or os.path.dirname(os.path.abspath(__file__))
os.makedirs(STORAGE_DIR, exist_ok=True)
DATA_FILE = os.path.join(STORAGE_DIR, "bank_data.json")

OWNER_FIO = "Иванов Роман Игоревич"
OWNER_FIO_LAT = "Ivanov Roman Igorevich"
OWNER_DOB = "01.07.2008"

DEFAULT_DATA = {
    "name": "Роман",
    "balance": 0,
    "card_last4": "4266",
    "documents": {
        "passport": {
            "title": "Паспорт РФ",
            "color": "#C2185B",
            "icon": "badge",
            "sections": {
                "Основное": {"Серия и номер паспорта": "0000 123456"},
                "Владелец": {
                    "ФИО": OWNER_FIO,
                    "ФИО (латинскими буквами)": OWNER_FIO_LAT,
                    "Дата рождения": OWNER_DOB,
                    "Пол": "Мужской",
                },
                "Документ": {
                    "Код подразделения": "000-000",
                    "Кем выдан": "ГУ МВД РОССИИ",
                    "Дата выдачи": "01.08.2022",
                },
                "Адрес": {"Адрес регистрации": "Россия, г. Примерный, ул. Центральная, д. 1"},
            },
        },
        "snils": {
            "title": "СНИЛС",
            "color": "#2E7D32",
            "icon": "shield",
            "sections": {
                "Основное": {"Номер": "000-000-000 00"},
                "Владелец": {
                    "ФИО": OWNER_FIO,
                    "Дата рождения": OWNER_DOB,
                    "Место рождения": "г. Примерный",
                    "Дата регистрации": "01.01.2015",
                },
            },
        },
        "inn": {
            "title": "ИНН",
            "color": "#EF6C00",
            "icon": "shield",
            "sections": {
                "Основное": {"ИНН": "000000000000"},
                "Владелец": {
                    "ФИО": OWNER_FIO,
                    "Дата рождения": OWNER_DOB,
                },
            },
        },
    },
}

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return DEFAULT_DATA.copy()

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
