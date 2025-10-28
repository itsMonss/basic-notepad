import sys
from PyQt6.QtWidgets import (
    QApplication,
)
from src.logic import AppLogic
from src.color_manager import ColorManager, UiMode, RoleType

# from src.utility import load_stylesheet

qss = f"""
    QWidget#central_widget {{
        background-color: {ColorManager.get(RoleType.Background)};
    }}

    #list_widget {{
        background-color: {ColorManager.get(RoleType.Surface)};
        color: {ColorManager.get(RoleType.TextPrimary)};
    }}

    #text_input {{
        background-color: {ColorManager.get(RoleType.Surface)};
        color: {ColorManager.get(RoleType.TextPrimary)};
    }}
    """

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(qss)

    window = AppLogic()
    window.show()
    sys.exit(app.exec())
