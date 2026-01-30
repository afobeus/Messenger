# -*- coding: utf-8 -*-


def login_exists(login, db_cursor):
    """Returns True if given login exists in database else returns False"""
    same_logins = db_cursor.execute(f"""SELECT login FROM users
    WHERE login = "{login}" """).fetchall()
    return bool(same_logins)


def register_user(login, password, db_cursor):
    """Executes registration process in database, but does not commit changes"""
    db_cursor.execute(f"""INSERT INTO users(login, password, dialogs_with)
    VALUES("{login}", "{password}", "0")""").fetchall()
    add_message(0, get_id_by_login(login, db_cursor), "Рад приветствовать тебя в моём мессенджере!", db_cursor)
    return True


def check_password(login, password, db_cursor):
    """Returns True if given password is similar to database password"""
    real_password = db_cursor.execute(f"""SELECT password FROM users
    WHERE login = "{login}" """).fetchone()[0]
    return password == real_password


def was_singed_in(user_ip, db_cursor):
    """Returns True if activity with such IP exists and given IP was signed last time
    else returns False"""
    result = db_cursor.execute(f"""SELECT was_signed
    FROM ip_activity WHERE IP = "{user_ip}" """).fetchall()
    return bool(result) and result[0][0] == "Yes"


def get_last_id(user_ip, db_cursor):
    """Returns was_singed and last_login of user with such IP"""
    last_login = db_cursor.execute(f"""SELECT last_user_id
    FROM ip_activity WHERE IP = "{user_ip}" """).fetchone()
    return last_login[0]


def create_activity(user_ip, login, db_cursor):
    """Adds activity with given IP and login to database"""
    db_cursor.execute(f"""INSERT INTO ip_activity(ip, was_signed, last_user_id)
    VALUES ("{user_ip}", "Yes", "{get_id_by_login(login, db_cursor)}")""")
    return True


def get_id_by_login(login, db_cursor):
    """Returns id of user with given login"""
    result = db_cursor.execute(f"""SELECT id FROM users WHERE login = "{login}"
    LIMIT 1""").fetchone()
    return result[0]


def get_chats_info(user_id, db_cursor):
    """Returns string, which contains info about all user contacts, separated with "\\".
    Each info contains user id, login, last message, separated with comma"""
    dialog_ids = db_cursor.execute(f"""SELECT dialogs_with from users
    WHERE id = "{user_id}" """).fetchone()
    if dialog_ids[0] is None:
        return ""
    dialog_ids = tuple(map(int, dialog_ids[0].split(',')))
    if len(dialog_ids) == 1:
        contacts = db_cursor.execute(f"""SELECT id, login from users
        WHERE id = {dialog_ids[0]}""").fetchall()
    else:
        contacts = db_cursor.execute(f"""SELECT id, login from users
        WHERE id IN {dialog_ids}""").fetchall()

    search_ids = list(' '.join(sorted([str(user_id), str(contact[0])])) for contact in contacts)
    result = []
    for index in range(len(contacts)):
        contact = contacts[index]
        result.append([str(contact[0]), contact[1], search_ids[index]])
    result.sort(key=lambda x: x[2])
    search_ids = tuple(sorted(search_ids))
    if len(search_ids) == 1:
        last_messages = db_cursor.execute(f"""SELECT text FROM messages WHERE search_id = 
        "{search_ids[0]}" ORDER BY search_id LIMIT 1""").fetchone()
    else:
        last_messages = []
        for search_id in search_ids:
            message = db_cursor.execute(f"""SELECT text FROM messages
            WHERE search_id = "{search_id}" """).fetchone()
            if message is None:
                message = ("",)
            last_messages.append(message[0])
    for index in range(len(last_messages)):
        result[index][2] = last_messages[index]
    return "\\".join(','.join(info) for info in result)


def get_messages(user_id, contact_id, db_cursor):
    """Returns last 50 messages in format: f/t(f - from contact, t - to contact)datetime, text
    Example: f12.06.2015 12:12 Hello, Vasya! Messages are """
    search_id = ' '.join(sorted([str(user_id), str(contact_id)]))
    messages = db_cursor.execute(f"""SELECT from_id, text, time FROM messages
    WHERE search_id = "{search_id}" """).fetchall()
    return '\\'.join([','.join(['t' if message[0] == int(user_id) else 'f', message[1], str(message[2])])
                      for message in messages])


def create_dialog(user_1_id, user_2_id, db_cursor):
    dialogs_with_ids = db_cursor.execute(f"""SELECT dialogs_with FROM users
     WHERE id = {user_1_id}""").fetchone()
    if user_2_id in dialogs_with_ids:
        return True
    db_cursor.execute(f"""UPDATE users SET dialogs_with = dialogs_with || ",{user_2_id}"
    WHERE id = {user_1_id}""")
    db_cursor.execute(f"""UPDATE users SET dialogs_with = dialogs_with || ",{user_1_id}"
    WHERE id = {user_2_id}""")
    return True


def add_message(from_id, to_id, text, db_cursor):
    search_id = ' '.join(sorted([str(from_id), str(to_id)]))
    db_cursor.execute(f"""INSERT INTO messages(search_id, from_id, to_id, text, time)
    VALUES ("{search_id}", {from_id}, {to_id}, "{text}", datetime("now"))""")
    return True


def logout(user_ip, db_cursor):
    db_cursor.execute(f"""UPDATE ip_activity
    SET was_signed = "No"
    WHERE IP = "{user_ip}" """)
    return True


def activity_exists(user_ip, db_cursor):
    same_activities = db_cursor.execute(f"""SELECT IP
    FROM ip_activity WHERE IP = "{user_ip}" """).fetchone()
    return same_activities is not None


def update_activity(user_ip, sign, login, db_cursor):
    db_cursor.execute(f"""UPDATE ip_activity
    SET was_signed = "{sign}", last_user_id = {get_id_by_login(login, db_cursor)}
    WHERE IP = "{user_ip}" """)
    return True


def get_login_by_id(user_id, db_cursor):
    login = db_cursor.execute(f"""SELECT login FROM users WHERE id = {user_id}""").fetchone()[0]
    return login
