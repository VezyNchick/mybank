import base64
import io
import os
import flet as ft
from storage import save_data

def _compress_image_b64(file_path: str) -> str:
    try:
        from PIL import Image
        with Image.open(file_path) as img:
            img = img.convert("RGB")
            img.thumbnail((256, 256))
            buf = io.BytesIO()
            img.save(buf, format="JPEG", quality=85)
            return base64.b64encode(buf.getvalue()).decode("utf-8")
    except Exception:
        with open(file_path, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")

def build_user_avatar(data: dict, radius: int = 38, icon_size: int = 38, on_click=None):
    b64 = data.get("avatar_b64", "")
    size = radius * 2

    if b64:
        avatar = ft.Container(
            width=size,
            height=size,
            border_radius=radius,
            bgcolor="#2C2C2E",
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Image(
                src_base64=b64,
                width=size,
                height=size,
                fit=ft.ImageFit.COVER,
            ),
        )
    else:
        avatar = ft.CircleAvatar(
            content=ft.Icon(ft.Icons.PERSON, size=icon_size, color=ft.Colors.WHITE),
            radius=radius,
            bgcolor="#2C2C2E",
        )

    if on_click:
        return ft.Container(
            ink=True,
            border_radius=radius,
            on_click=on_click,
            content=avatar,
        )
    return avatar

def attach_avatar_picker(page: ft.Page, data: dict, on_updated, notify):
    def on_result(e: ft.FilePickerResultEvent):
        if e.files and len(e.files) > 0:
            chosen_path = e.files[0].path
            try:
                data["avatar_b64"] = _compress_image_b64(chosen_path)
                save_data(data)
                notify("Аватарка обновлена")
                on_updated()
            except Exception as ex:
                notify(f"Ошибка фото: {ex}")

    picker = ft.FilePicker(on_result=on_result)
    page.overlay.append(picker)
    page.update()

    def open_picker(e=None):
        start_dir = "C:\\" if os.name == "nt" and os.path.exists("C:\\") else None
        picker.pick_files(
            dialog_title="Выберите фото для аватарки",
            initial_directory=start_dir,
            allowed_extensions=["png", "jpg", "jpeg", "webp"],
            allow_multiple=False,
        )

    return open_picker
