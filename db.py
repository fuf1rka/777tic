import sqlite3
import hashlib
import os

conn = sqlite3.connect('db.db')

def create_table():
    cursor = conn.cursor()
    cursor.execute('''
    create table if not exists users(
        id integer primary key autoincrement,
        login text not null,
        password text not null
    )
    ''')
    conn.commit()

def hash_password(password):
    salt1 = os.urandom(32)
    #print(salt1)
    #salt = 'keyeyejh'.encode()
    key = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt1,
        10000
    )
    return salt1.hex() + key.hex()


def v_password(hashed_password, password):
    salt = bytes.fromhex(hashed_password[:64])
    key = bytes.fromhex(hashed_password[64:])

    new_key = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt,
        10000
    )

    return key == new_key


def select_user(login):
    cursor = conn.cursor()
    cursor.execute('select * from users where login = ?', (login,))
    if cursor.fetchone():
        return True
    return False

def reg(login, password):
    if not select_user(login):
        cursor = conn.cursor()
        cursor.execute('insert into users (login, password) values (?,?)', (login,hash_password(password)))
        conn.commit()
        return True
    return False

def get_hash_password(login):
    cursor = conn.cursor()
    cursor.execute('select * from users where login = ?', (login,))
    return  cursor.fetchone()[2]


def auth_db(login, password):
    cursor = conn.cursor()
    cursor.execute('select * from users where login = ? and password = ?', (login,))
    if cursor.fetchone():
        return True
    return False

