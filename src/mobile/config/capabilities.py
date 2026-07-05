import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


def android_capabilities() -> dict:
    app_path = os.getenv("ANDROID_APP_PATH", "")
    if app_path:
        app_path = str(Path(app_path).expanduser().resolve())

    return {
        "platformName": "Android",
        "automationName": "UiAutomator2",
        "deviceName": os.getenv("ANDROID_DEVICE_NAME", "Android Emulator"),
        "app": app_path,
        "appPackage": os.getenv("ANDROID_APP_PACKAGE", "org.wikipedia"),
        "appActivity": os.getenv("ANDROID_APP_ACTIVITY", "org.wikipedia.main.MainActivity"),
        "autoGrantPermissions": True,
        "newCommandTimeout": 120,
    }
