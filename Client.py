import json
import socket
import threading
from datetime import datetime
from protocol import send_message, recv_message
from rsa import generate_keys, encrypt, decrypt


HOST = "127.0.0.1"
PORT = 8080


def receive(sock):
    while True:
        try:
            raw = recv_message(sock)
            if raw is None:
                print("Server is closed")
                break
            cipher = json.loads(raw.decode())
            msg = decrypt(cipher, private_key)
            now = datetime.now().strftime("%H:%M")
            print(f"[{now}] {msg}")
        except OSError:
            print("Server is closed")
            break


client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

server_key = json.loads(recv_message(client).decode())
public_key, private_key = generate_keys()
send_message(client, json.dumps(public_key).encode())

threading.Thread(target=receive, args=(client,), daemon=True).start()

while True:
    text = input("=>")
    if text == "exit":
        break
    try:
        cipher = encrypt(text, server_key)
        send_message(client, json.dumps(cipher).encode())
    except OSError:
        print("Server is closed")
        break