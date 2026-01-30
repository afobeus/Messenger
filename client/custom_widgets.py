import sys


from PyQt5.QtGui import QMouseEvent
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap, QFont
from PyQt5.QtWidgets import QWidget, QApplication, QGridLayout, QLabel, QVBoxLayout


MAX_LAST_MESSAGE_LEN = 32


def except_hook(cls, exception, traceback):
    sys.__excepthook__(cls, exception, traceback)


class ChatWidget(QWidget):
    def __init__(self, contact_id, contact_name, last_message):
        super().__init__()
        self.contact_id = contact_id
        self.click_function = None
        self.setup_ui(contact_name, last_message)

    def setup_ui(self, contact_name, last_message):
        self.setWindowFlags(Qt.FramelessWindowHint)  # deleting window frame
        self.setMinimumSize(250, 50)
        self.setMaximumSize(250, 60)
        self.main_layout = QGridLayout(self)
        self.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(5, 5, 5, 5)

        # setting user avatar
        """self.avatar_pixmap = QPixmap("designs/black.png")
        self.image_show_label = QLabel(self)
        self.image_show_label.setMinimumSize(50, 50)
        self.image_show_label.setPixmap(self.avatar_pixmap)
        self.main_layout.addWidget(self.image_show_label, 0, 0)"""

        # setting user's name and last message
        standard_font = QFont("Roboto", 11)
        self.labels_layout = QVBoxLayout()
        self.labels_layout.setContentsMargins(5, 0, 5, 0)
        self.contact_name_label = QLabel(contact_name.capitalize(), self)
        self.contact_name_label.setMinimumSize(230, 25)
        self.contact_name_label.setContentsMargins(5, 0, 5, 0)
        self.contact_name_label.setFont(standard_font)
        self.labels_layout.addWidget(self.contact_name_label)
        self.last_message_label = QLabel(self)
        self.last_message_label.setMinimumSize(230, 25)
        self.last_message_label.setContentsMargins(5, 0, 5, 0)
        self.last_message_label.setFont(standard_font)
        self.update_last_message(last_message)
        self.labels_layout.addWidget(self.last_message_label)
        self.main_layout.addLayout(self.labels_layout, 0, 1)

        self.contact_name_label.setStyleSheet("""
        background-color: rgb(40,168,233);
        border-radius: 10px;""")
        self.last_message_label.setStyleSheet("""
        background-color: rgb(192, 192, 192);
        border-radius: 10px;""")

    def update_last_message(self, message):
        if len(message) > MAX_LAST_MESSAGE_LEN:
            message = message[:30] + "..."
        self.last_message_label.setText(message)

    def set_click_function(self, function):
        self.click_function = function

    def mousePressEvent(self, a0: QMouseEvent) -> None:
        if self.click_function is None:
            return
        self.click_function(self.contact_id)

    def get_contact_name(self):
        return self.contact_name_label.text()


class MessageWidget(QWidget):
    def __init__(self, direction, message_text):
        super().__init__()
        self.setup_ui(direction, message_text)

    def setup_ui(self, direction,  message_text):
        self.setWindowFlags(Qt.FramelessWindowHint)  # deleting window frame
        self.setMinimumSize(200, 50)
        self.setMaximumSize(1_000_000, 50)
        self.main_layout = QGridLayout(self)
        self.main_layout.setContentsMargins(5, 5, 5, 5)
        self.setLayout(self.main_layout)
        if direction == 't':
            self.setStyleSheet("""
            background-color: rgb(40,168,233);
            border-radius: 15px;""")
        else:
            self.setStyleSheet("""
            background-color: rgb(192, 192, 192);
            border-radius: 15px;""")

        standard_font = QFont("Roboto", 13)
        self.message_label = QLabel(message_text, self)
        self.message_label.setFont(standard_font)
        self.message_label.setContentsMargins(10, 0, 10, 0)
        self.main_layout.addWidget(self.message_label)
