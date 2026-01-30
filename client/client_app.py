# -*- coding: utf-8 -*-


import sys
import requests

from PyQt5.QtCore import Qt
from client_requests import login_exists, sign_in, register_user, was_signed_in, \
    get_self_ip, create_activity, get_last_id, activity_exists, update_activity
from client_requests import RequestFailure, OldVersionException

from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from designs.sign_in_design import UiSignInWindow
from messenger import MessengerWindow

PROHIBITED_LOGINS = ["error", "support", "developerChannel"]
self_id = None


def except_hook(cls, exception, traceback):
    sys.__excepthook__(cls, exception, traceback)


def raise_error_messagebox(message):
    """Creates error messagebox with given message"""
    error_window = QMessageBox()
    error_window.setWindowTitle("Ошибка")
    error_window.setIcon(QMessageBox.Critical)
    error_window.setText(message)
    error_window.exec()
    sys.exit(-1)


def login_correct(login):
    """Returns True if login is not empty and contains only english letters and not in
     prohibited logins else False"""
    if login in PROHIBITED_LOGINS:
        return False
    if not 1 <= len(login) <= 20:
        return False
    for letter in login:
        if not 65 <= ord(letter) <= 90 and not 97 <= ord(letter) <= 122:
            return False
    return True


def password_correct(password):
    """Returns True if password is not empty, contains english letters and though one digit
     else False"""
    if not 1 <= len(password) <= 20:
        return False
    contains_digit = False
    contains_letter = False
    for symbol in password:
        if symbol.isdigit():
            contains_digit = True
        elif 65 <= ord(symbol) <= 90 or 97 <= ord(symbol) <= 122:
            contains_letter = True
        else:
            return False
    return contains_digit and contains_letter


def download_pictures():
    logout_picture = requests.get("https://i.imgur.com/dsZ01aA.png")
    send_picture = requests.get("https://i.imgur.com/yIYhypa.png")

    out_picture = open("logout.png", "wb")
    out_picture.write(logout_picture.content)
    out_picture.close()
    out_picture = open("send.png", "wb")
    out_picture.write(send_picture.content)
    out_picture.close()


def start_messenger():
    download_pictures()
    user_id = get_last_id(self_ip)
    messenger = MessengerWindow(user_id)
    messenger.show()
    exit_code = app.exec()
    messenger.stop_updating()
    sys.exit(exit_code)


class SignInWindow(QMainWindow, UiSignInWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.proceed_button.clicked.connect(self.sign_in_on_click)

    def sign_in_on_click(self):
        # getting data from edits
        user_login = self.login_edit.text().strip()

        # proceeding to registration or logging in
        password = self.password_edit.text().strip()
        if login_exists(user_login):
            if sign_in(user_login, password):
                self_ip = get_self_ip()
                if activity_exists(self_ip):
                    update_activity(self_ip, "Yes", user_login)
                else:
                    create_activity(self_ip, user_login)
                self.close()
            else:
                self.result_label.setText("Неверный логин или пароль")
        else:
            if not login_correct(user_login):
                self.result_label.setText("Логин должен состоять только из латинских букв и не"
                                          "быть длиной больше 20 символов")
                return
            elif not password_correct(password):
                self.result_label.setText("Пароль должен состоять только из латинских букв и \n"
                                          "цифр и не быть длиной больше 20 символов")
                return
            try:
                if register_user(user_login, password):
                    self_ip = get_self_ip()
                    if activity_exists(self_ip):
                        update_activity(self_ip, "Yes", user_login)
                    else:
                        create_activity(self_ip, user_login)
                    self.close()
            except RequestFailure:  # зачем я это писал???
                self.sign_in_on_click()
                return

    def keyPressEvent(self, event) -> None:
        if event.key() == Qt.Key_Enter or event.key() == Qt.Key_Return:
            self.sign_in_on_click()


if __name__ == "__main__":
    sys.excepthook = except_hook

    # running app
    self_ip = get_self_ip()
    try:
        was_signed_in_last_time = was_signed_in(self_ip)
    except OldVersionException:
        error_app = QApplication(sys.argv)
        raise_error_messagebox("Вы используете устаревшую версию приложения")
    except Exception:
        raise_error_messagebox("Произошла техническая ошибка, но не волнуйтесь!"
                               "Высококвалифицированная уборщица уже занимается вашей проблемой")

    try:
        app = QApplication(sys.argv)
        if was_signed_in_last_time:
            start_messenger()
        else:
            sing_in_app = QApplication(sys.argv)
            sign_in_window = SignInWindow()
            sign_in_window.show()
            sing_in_app.exec()
            was_signed_in_last_time = was_signed_in(self_ip)
            if was_signed_in_last_time:
                start_messenger()

    except Exception as error:
        raise_error_messagebox("Произошла техническая ошибка, но не волнуйтесь!"
                               "Высококвалифицированная уборщица уже занимается вашей проблемой")
