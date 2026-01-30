# -*- coding: utf-8 -*-


import socket
import datetime
import sys
import sqlite3

import database_requests
from database_requests import login_exists, register_user, check_password, \
    was_singed_in, create_activity, get_last_id, get_messages,\
    create_dialog, get_id_by_login, add_message, logout,\
    activity_exists, update_activity, get_login_by_id

CLIENT_REQUESTS_BY_INDEXES = ["send", "login exists", "register", "sign in",
                              "was signed in", "create activity", "get last id",
                              "get chats info", "get messages", "create dialog",
                              "get_id_by_login", "get updates", "logout",
                              "activity exists", "update activity", "get login by id",
                              "has updates"]
CURRENT_APP_VERSION = "1.0"
updates = {}


def read_data(connection):
    """Reads data from given connection and returns decoded string"""
    return connection.recv(32768).decode("utf-8", errors="replace")


def parse_request(data):
    """Parses data and returns the request type, user app version and other left request args"""
    request_type = CLIENT_REQUESTS_BY_INDEXES[int(data[5:7])]
    app_version = data[16:data.index('_')]
    request_text = data[data.index('_') + 1:]
    return request_type, app_version, request_text


def write_logs(message):
    """Decorates given message and writes it in logs.txt"""
    print(message)
    with open("logs.txt", 'a', encoding="utf-8") as logs:
        logs.write(f"[{datetime.datetime.now()}] " + message + '\n')


def send_message(data, db_cursor):
    first_space_index = data.index(' ')
    second_space_index = data[first_space_index + 1:].index(' ') + first_space_index + 1
    from_id, to_id, text = [data[:first_space_index],
                            data[first_space_index + 1:second_space_index],
                            data[second_space_index + 1:]]
    if to_id in updates:
        updates[to_id].append(' '.join([from_id, text]))
    else:
        updates[to_id] = [' '.join([from_id, text])]
    add_message(from_id, to_id, text, db_cursor)
    return True


def get_updates(user_id, db_cursor):
    if updates.get(user_id):
        server_reply = '\\'.join(updates.get(user_id))
        updates.pop(user_id)
        return server_reply
    return ""


def has_updates(user_id, db_cursor):
    return bool(updates.get(user_id))


def get_chats_info(user_id, db_cursor):
    if updates.get(user_id):
        updates.pop(user_id)
    return database_requests.get_chats_info(user_id, db_cursor)


def start_server():
    """Creates the main socket and database connection, returns them all"""
    try:
        accepting_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        accepting_socket.bind(("", 49_000))
        accepting_socket.listen()
        db_connection = sqlite3.connect("db.db")
        db_cursor = db_connection.cursor()
    except Exception as error:
        write_logs("There was a problem at starting server:\n" + str(error))
        sys.exit(-1)
    write_logs("\n\n\n\n\nServer started with no exceptions")

    return accepting_socket, db_connection, db_cursor


PROCESSING_FUNCTIONS_BY_REQUESTS = {"login exists": login_exists, "register": register_user,
                                    "sign in": check_password, "was signed in": was_singed_in,
                                    "create activity": create_activity, "get last id": get_last_id,
                                    "get chats info": get_chats_info, "get messages": get_messages,
                                    "create dialog": create_dialog, "get_id_by_login": get_id_by_login,
                                    "send": send_message, "get updates": get_updates,
                                    "logout": logout, "activity exists": activity_exists,
                                    "update activity": update_activity,
                                    "get login by id": get_login_by_id, "has updates": has_updates}


def process_request():
    """Receives user connection and replies it"""
    while True:
        connection, user_address = accepting_socket.accept()
        data = read_data(connection)
        user_request, user_app_version, data = parse_request(data)
        if user_app_version != CURRENT_APP_VERSION:
            connection.send("old version".encode("utf-8"))
            connection.close()
            continue

        try:
            function = PROCESSING_FUNCTIONS_BY_REQUESTS[user_request]
            if user_request == "send":
                server_reply = str(function(data, db_cursor))
            else:
                server_reply = str(function(*data.split(), db_cursor))
            db_connection.commit()
            connection.send(server_reply.encode("utf-8"))
            connection.close()
        except Exception as error:
            connection.send("error".encode("utf-8"))
            connection.close()
            write_logs(f"There was a problem at request {user_request}:\n" + str(error))


if __name__ == "__main__":
    accepting_socket, db_connection, db_cursor = start_server()
    process_request()
