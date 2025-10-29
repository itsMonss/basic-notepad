from src.ui import AppUI
from src.database import Database
from PyQt6.QtWidgets import QListWidgetItem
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
        if not item:
            self.text_input.clear()
            return
        data = item.data(Qt.ItemDataRole.UserRole)
        note = Database.get_note(data)
        if note:
            self.text_input.setText(note["text"])

    def on_click_new_file(self):
        self.list_widget.clearSelection()
        self.list_widget.setCurrentRow(-1)
        self.text_input.clear()

    def on_click_save(self):
        current_row = self.list_widget.currentRow()
        print(current_row)

        if current_row == -1:
            title = f"Note-{self.list_widget.count() + 1}"
            text = self.text_input.toPlainText()
            is_success, id = Database.save_note(title, text)

            if is_success:
                item = QListWidgetItem(title)
                item.setData(Qt.ItemDataRole.UserRole, id)
                self.list_widget.addItem(item)
                self.text_input.clear()
        else:
            item = self.list_widget.currentItem()
            if item:
                data = item.data(Qt.ItemDataRole.UserRole)
                Database.update_note(data, self.text_input.toPlainText())

    def on_click_delete(self):
        item = self.list_widget.currentItem()
        if not item:
            return
        data = item.data(Qt.ItemDataRole.UserRole)
        if data:
            is_success = Database.delete_note(data)
            if is_success:
                row = self.list_widget.row(item)
                self.list_widget.takeItem(row)
                self.text_input.clear()

    def on_click_exit(self):
        self.close()
