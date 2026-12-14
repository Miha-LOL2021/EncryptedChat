import socket
import threading
from datetime import datetime
from protocol import send_message, recv_message


def receive(sock):
    while True:
        try:
            msg = recv_message(sock)
            if msg is None:
                print("Server is closed")
                break
            now = datetime.now().strftime("%H:%M")
            print(f"[{now}] {msg.decode(errors='replace')}")
        except OSError:
            print("Server is closed")
            break


HOST = "127.0.0.1"
PORT = 8080

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

threading.Thread(target=receive, args=(client,), daemon=True).start()

while True:
    text = input("=>")
    if text == "exit":
        break
    try:
        send_message(client, text.encode())
    except OSError:
        print("Server is closed")
        break