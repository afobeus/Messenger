# -*- coding: utf-8 -*-


import socket
"91.142.79.70"
SERVER_IP = "91.142.77.62"
APP_VERSION = "1.0"


def request(request_type, request_text):
    """Decorates in request syntax and sends any request text to server"""
    server_processing_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_processing_socket.connect((SERVER_IP, 49_000))
    server_processing_socket.send(f"type:{str(request_type).ljust(3, ' ')}\
version:{APP_VERSION}_{request_text}".encode("utf-8"))
    server_reply = server_processing_socket.recv(32768).decode("utf-8", errors="replace")
    server_processing_socket.close()
    return server_reply


def login_exists(login):
    """Makes request and returns True if such login exists else returns False.
    In case of some error at server raises RequestFailure exception"""
    server_reply = request(1, login)
    if server_reply not in ["True", "False"]:
        raise RequestFailure("Server error at checking login exists")
    return server_reply == "True"


def register_user(login, password):
    """Makes request and returns True if user was registered successfully else
    raises RequestFailure exception"""
    server_reply = request(2, ' '.join(str(elem) for elem in [login, password]))
    if not server_reply == "True":
        raise RequestFailure("Server error at registering")
    return server_reply == "True"


def sign_in(user, password):
    """Makes request and returns True if password and login are correct else returns False.
    In case of some error at server raises RequestFailure exception"""
    server_reply = request(3, f"{user} {password}")
    if server_reply not in ["True", "False"]:
        raise RequestFailure("Server error at signing in")
    return server_reply == "True"


def was_signed_in(user_ip):
    """Makes request and returns True if user with such IP was logged in last time
     else returns False. In case of some error at server raises RequestFailure exception"""
    server_reply = request(4, user_ip)
    if server_reply not in ["True", "False"]:
        raise RequestFailure("Server error at signing in")
    return server_reply == "True"


def create_activity(user_ip, login):
    """Makes request and returns True if creating activity was successful
    else raises RequestFailure exception"""
    server_reply = request(5, ' '.join(str(elem) for elem in [user_ip, login]))
    if server_reply != "True":
        raise RequestFailure("Server error at creating activity")
    return server_reply == "True"


def get_last_id(user_ip):
    """Makes request and returns last id by given user IP"""
    server_reply = request(6, user_ip)
    return server_reply


def get_chats_info(user_id):
    """...
    In case of some error at server raises RequestFailure exception"""
    server_reply = request(7, user_id)
    if server_reply == "error":
        raise RequestFailure("Server error at getting chats info")
    if not server_reply:
        return []
    result = []
    for contact in server_reply.split("\\"):
        first_comma_index = contact.index(',')
        second_comma_index = contact[first_comma_index + 1:].index(',') + first_comma_index + 1
        result.append([contact[:first_comma_index], contact[first_comma_index + 1:second_comma_index],
                       contact[second_comma_index + 1:]])
    return result


def get_messages(user_id, contact_id):
    """vasa"""
    server_reply = request(8, ' '.join(str(elem) for elem in [user_id, contact_id]))
    if server_reply == "error":
        raise RequestFailure("Server error at getting messages")
    if not server_reply:
        return []
    result = []
    for message in server_reply.split("\\"):
        second_comma_index = message[2:].index(',') + 2
        result.append([message[0], message[2:second_comma_index],
                       message[second_comma_index + 1:]])
    return result


def create_dialog(user_1_id, user_2_id):
    server_reply = request(9, ' '.join(str(elem) for elem in [user_1_id, user_2_id]))
    if server_reply == "error":
        raise RequestFailure("Server error at creating dialog")
    return True


def get_id_by_login(login):
    server_reply = request(10, login)
    if server_reply == "error":
        raise RequestFailure("Server error at get_id_by_login")
    return server_reply


def send_message(from_id, to_id, message_text):
    server_reply = request(0, ' '.join(str(elem) for elem in [from_id, to_id, message_text]))
    if server_reply == "error":
        raise RequestFailure("Server error at getting sending message")
    return server_reply


def logout(user_ip):
    server_reply = request(12, user_ip)
    if server_reply == "error":
        raise RequestFailure("Server error at logging out")
    return server_reply == "True"


def activity_exists(user_ip):
    server_reply = request(13, user_ip)
    if server_reply == "error":
        raise RequestFailure("Server error at activity exists")
    return server_reply == "True"


def update_activity(user_ip, sign, last_login):
    server_reply = request(14, ' '.join(str(elem) for elem in [user_ip, sign, last_login]))
    if server_reply == "error":
        raise RequestFailure("Server error at updating activity")
    return server_reply == "True"


def get_updates(user_id):
    server_reply = request(11, user_id)
    if server_reply == "error":
        raise RequestFailure("Server error at getting updates")
    if not server_reply:
        return []
    return [[int(elem[:elem.find(' ')]), elem[elem.find(' ') + 1:]] for elem in server_reply.split('\\')]


def get_login_by_id(user_id):
    server_reply = request(15, user_id)
    if server_reply == "error":
        raise RequestFailure("Server error at get_login_by_id")
    return server_reply


def has_updates(user_id):
    server_reply = request(16, user_id)
    if server_reply == "error":
        raise RequestFailure("Server error at get_login_by_id")
    return server_reply == "True"


def get_self_ip():
    """Returns this computer IP"""
    return socket.gethostbyname(socket.gethostname())


class RequestFailure(Exception):
    def __init__(self, message):
        super().__init__(message)


class OldVersionException(RequestFailure):
    pass
