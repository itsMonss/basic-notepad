from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QHBoxLayout,
    QListWidget,
    QTextEdit,
)
from PyQt6.QtGui import QAction, QIcon
from PyQt6.QtCore import Qt


class AppUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.create_widget()

    def init_ui(self):
        central_widget = QWidget()
        central_widget.setObjectName("central_widget")
        self.setCentralWidget(central_widget)
        self.app_layout = QHBoxLayout()
        central_widget.setLayout(self.app_layout)
        self.setGeometry(100, 100, 600, 400)
        self.setWindowTitle("Test")

        # Testing

    def create_widget(self):
        self.list_widget = QListWidget()
        self.text_input = QTextEdit()

        self.list_widget.setObjectName("list_widget")
        self.text_input.setObjectName("text_input")

        self.app_layout.addWidget(self.list_widget, 3)
        self.app_layout.addWidget(self.text_input, 7)

        # Top Bar
        menu_bar = self.menuBar()
        file_menu = menu_bar.addMenu("File")
        self.new_file_action = QAction("New File", self)
        self.save_action = QAction("Save", self)
        self.delete_action = QAction("Delete", self)
        self.exit_action = QAction("Exit", self)

        file_menu.addAction(self.new_file_action)
        file_menu.addAction(self.save_action)
        file_menu.addAction(self.delete_action)
        file_menu.addSeparator()
        file_menu.addAction(self.exit_action)

    def test(self):
        print("hello world")

        # menu_bar = self.menuBar()
        # file_menu = menu_bar.addMenu("File")
        # new_action = QAction("New", self)
        # new_action.triggered.connect(self.test)
        # file_menu.addAction(new_action)
