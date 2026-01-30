# -*- coding: utf-8 -*-
import threading
import time

from PyQt5.QtCore import Qt, pyqtSignal, QObject
from PyQt5.QtWidgets import QMainWindow, QMessageBox, QFrame, QScrollBar
from client_requests import get_chats_info, get_messages, create_dialog, get_id_by_login,\
    login_exists, send_message, logout, get_self_ip, get_updates, get_login_by_id, has_updates

from designs.messenger_design import UiMessengerWindow
from custom_widgets import ChatWidget, MessageWidget


def raise_error_messagebox(message):
    """Creates error messagebox with given message"""
    error_window = QMessageBox()
    error_window.setWindowTitle("Ошибка")
    error_window.setIcon(QMessageBox.Critical)
    error_window.setText(message)
    error_window.exec()


def read_update(connection):
    data_piece = connection.recv(1024)
    data = data_piece
    while data_piece:
        data_piece = connection.recv(1024)
        data += data_piece
    return data.decode("utf-8", errors="replace")


def parse_update(update):
    first_space_index = update.find(' ')
    second_space_index = update[first_space_index + 1:].find(' ') + first_space_index + 1
    return update[first_space_index + 1:second_space_index], update[second_space_index + 1:]


class MessengerWindow(QMainWindow, UiMessengerWindow):
    def __init__(self, user_id):
        super().__init__()
        self.setupUi(self)
        self.chats_widgets, self.messages_widgets, = {}, []
        self.user_id = user_id
        self.cur_chat_id = None
        self.communicate = Communicate()
        self.updater = Updater(self.user_id)
        self.start_messenger()

    def start_messenger(self):
        self.set_stylesheets()
        self.send_button.clicked.connect(self.send_message_on_press)
        self.settings_button.clicked.connect(self.logout_on_press)
        self.communicate.update_signal.connect(self.update_messages)
        self.updater.set_signal(self.communicate)
        self.load_content()

    def set_stylesheets(self):
        self.messages_area.setFrameShape(QFrame.NoFrame)
        self.chats_area.setFrameShape(QFrame.NoFrame)
        self.message_edit.setContentsMargins(5, 0, 0, 0)
        self.message_edit.setTextMargins(5, 0, 5, 0)
        self.login_search_edit.setTextMargins(5, 0, 5, 0)

    def load_content(self):
        chats_list = get_chats_info(self.user_id)
        for chat_info in chats_list:
            self.add_chat(*chat_info)
        self.disable_edit_and_send()

    def add_chat(self, contact_id, contact_name, last_message):
        chat_widget = ChatWidget(contact_id, contact_name, last_message)
        chat_widget.set_click_function(self.load_chat)
        self.chats_widgets[contact_id] = chat_widget
        self.chats_layout.addWidget(chat_widget)

    def add_message(self, direction, message_text):
        message_widget = MessageWidget(direction, message_text)
        self.messages_widgets.append(message_widget)
        self.messages_area_layout.addWidget(message_widget)

    def load_chat(self, contact_id):
        self.cur_chat_id = contact_id
        self.enable_edit_and_send()
        for widget in self.messages_widgets:
            try:
                widget.deleteLater()
            except RuntimeError:
                pass
        self.messages_widgets.clear()
        messages = get_messages(self.user_id, contact_id)
        for message in messages:
            self.add_message(*message[:2])
        print("value set")

    def disable_edit_and_send(self):
        self.message_edit.setVisible(False)
        self.send_button.setVisible(False)

    def enable_edit_and_send(self):
        self.message_edit.setVisible(True)
        self.send_button.setVisible(True)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Enter or event.key() == Qt.Key_Return:
            if self.login_search_edit.hasFocus():
                user_2_login = self.login_search_edit.text().strip()
                if not user_2_login:
                    return
                if not login_exists(user_2_login):
                    return
                user_2_login = self.login_search_edit.text().strip()
                user_2_id = get_id_by_login(user_2_login)
                if user_2_id in self.chats_widgets:
                    return
                if self.user_id == user_2_id:
                    return
                create_dialog(self.user_id, user_2_id)
                self.load_chat(user_2_id)
                self.add_chat(user_2_id, user_2_login, "")

            elif self.message_edit.hasFocus():
                self.send_message_on_press()

    def send_message_on_press(self):
        message_text = self.message_edit.text().strip().replace('\\', '/')
        if not message_text:
            return
        if len(message_text) > 1000:
            return

        send_message(self.user_id, self.cur_chat_id, message_text)
        self.add_message('t', message_text)
        self.message_edit.clear()
        self.chats_widgets[self.cur_chat_id].update_last_message(message_text)

    def logout_on_press(self):
        logout(get_self_ip())
        self.close()

    def update_messages(self):
        for contact_id, message_text in get_updates(self.user_id):
            if str(contact_id) == self.cur_chat_id:
                self.add_message('f', message_text)
                self.chats_widgets[str(contact_id)].update_last_message(message_text)
            elif str(contact_id) in self.chats_widgets:
                self.chats_widgets[str(contact_id)].update_last_message(message_text)
            else:
                self.add_chat(str(contact_id), get_login_by_id(contact_id), message_text)

    def stop_updating(self):
        self.updater.stop()


class Communicate(QObject):
    update_signal = pyqtSignal()


class Updater:
    def __init__(self, user_id):
        self.signal = None
        self.user_id = user_id
        self.updating_thread = threading.Thread(target=self.start)
        self.updating_thread.start()

    def set_signal(self, function):
        self.signal = function

    def start(self):
        self.ongoing = True
        while self.ongoing:
            time.sleep(1)
            if has_updates(self.user_id):
                self.signal.update_signal.emit()

    def stop(self):
        self.ongoing = False
