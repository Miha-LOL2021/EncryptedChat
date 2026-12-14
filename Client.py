import json
import socket
import sys
import threading
from datetime import datetime
from protocol import send_message, recv_message, send_encrypted, recv_encrypted
from rsa import generate_keys


PUBLIC_KEY, PRIVATE_KEY = generate_keys()
HOST = "127.0.0.1"
PORT = 8080


def receive(sock):
    while True:
        try:
            msg = recv_encrypted(sock, PRIVATE_KEY)
            if msg is None:
                print("Server is closed")
                break
            now = datetime.now().strftime("%H:%M")
            print(f"[{now}] {msg}")
        except (OSError, ValueError):
            print("Server is closed")
            break


username = input("Enter your username: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

raw = recv_message(client)
if raw is None:
    sys.exit("Server is closed")
server_key = json.loads(raw.decode())
send_message(client, json.dumps(PUBLIC_KEY).encode())

threading.Thread(target=receive, args=(client,), daemon=True).start()

send_encrypted(client, username, server_key)

while True:
    text = input("=>")
    if text == "exit":
        break
    if not text.strip():
        continue
    if len(text) > 500:
        print("message is too long")
        continue
    try:
        send_encrypted(client, text, server_key)
    except OSError:
        print("Server is closed")
        break