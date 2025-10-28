from src.ui import AppUI
from src.database import Database
from PyQt6.QtWidgets import QErrorMessage, QListWidgetItem
from PyQt6.QtCore import Qt


class AppLogic(AppUI):
    def __init__(self):
        super().__init__()
        self.new_file_action.triggered.connect(self.on_click_new_file)
        self.save_action.triggered.connect(self.on_click_save)
        self.delete_action.triggered.connect(self.on_click_delete)
        self.exit_action.triggered.connect(self.on_click_exit)

        self.list_widget.currentRowChanged.connect(self.on_row_change)

    def on_row_change(self, slot):
        item = self.list_widget.currentItem()
        data = item.data(Qt.ItemDataRole.UserRole)
        Database.get_note(data)

    def on_click_new_file(self):
        print("New File clicked")

    def on_click_save(self):
        title = "Note-" + str(self.list_widget.count() + 1)
        text = self.text_input.toPlainText()
        is_success, id = Database.save_note(title, text)

        if is_success:
            item = QListWidgetItem(title)
            item.setData(Qt.ItemDataRole.UserRole, id)
            self.list_widget.addItem(item)
            self.text_input.clear()

    def on_click_delete(self):
        item = self.list_widget.currentItem()
        data = item.data(Qt.ItemDataRole.UserRole)
        if data:
            is_success = Database.delete_note(data)
            if is_success:
                row = self.list_widget.row(item)
                self.list_widget.takeItem(row)

    def on_click_exit(self):
        self.close()
