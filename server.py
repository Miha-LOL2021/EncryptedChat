import json
import socket
import threading
from protocol import send_message, recv_message, send_encrypted, recv_encrypted
from rsa import generate_keys


PUBLIC_KEY, PRIVATE_KEY = generate_keys()
HOST = "0.0.0.0"
PORT = 8080

clients_lock = threading.Lock()
clients = {}


def handle_client(conn, addr):
    username = None
    try:
        send_message(conn, json.dumps(PUBLIC_KEY).encode())
        raw = recv_message(conn)
        if raw is None:
            return
        client_key = json.loads(raw.decode())
        username = recv_encrypted(conn, PRIVATE_KEY)
        if username is None:
            return
        print(f"{username} joined")
        broadcast(f"{username} joined the chat", conn)
        with clients_lock:
            clients[conn] = client_key, username
        while True:
            msg = recv_encrypted(conn, PRIVATE_KEY)
            if msg is None:
                break
            broadcast(f"{username}: {msg}", conn)
    except (OSError, ValueError):
        pass
    finally:
        if username is not None:
            print(f"{username} left")
            broadcast(f"{username} left the chat", conn)
        with clients_lock:
            clients.pop(conn, None)
        conn.close()


def broadcast(msg, sender):
    with clients_lock:
        targets = list(clients.items())
    for c, (key, _) in targets:
        if c is sender:
            continue
        try:
            send_encrypted(c, msg, key)
        except OSError:
            pass


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()


while True:
    conn, addr = server.accept()
    threading.Thread(target=handle_client, args=(conn, addr)).start()