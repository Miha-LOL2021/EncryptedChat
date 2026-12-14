import json
import socket
import threading
from protocol import send_message, recv_message
from rsa import generate_keys, encrypt, decrypt


PUBLIC_KEY, PRIVATE_KEY = generate_keys()
HOST = "0.0.0.0"
PORT = 8080

clients_lock = threading.Lock()
clients_keys = {}



def handle_client(conn, addr):
    try:
        send_message(conn, json.dumps(PUBLIC_KEY).encode())
        client_key = json.loads(recv_message(conn).decode())
        with clients_lock:
            clients_keys[conn] = client_key
        while True:
            raw = recv_message(conn)
            if raw is None:
                break
            cipher = json.loads(raw.decode())
            msg = decrypt(cipher, PRIVATE_KEY)
            print(addr, msg)
            broadcast(msg, conn)
    except (OSError, ValueError):
        pass
    finally:
        with clients_lock:
            clients_keys.pop(conn, None)
        conn.close()


def broadcast(msg, sender):
    with clients_lock:
        targets = list(clients_keys.items())
    for c, key in targets:
        if c is sender:
            continue
        try:
            cipher = encrypt(msg, key)
            send_message(c, json.dumps(cipher).encode())
        except IOError:
            pass


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()


while True:
    conn, addr = server.accept()
    threading.Thread(target=handle_client, args=(conn, addr)).start()