import socket
import threading
from protocol import send_message, recv_message


def handle_client(conn, addr):
    try:
        with clients_lock:
            clients.append(conn)
        while True:
            data = recv_message(conn)
            if data is None:
                break
            print(addr, data.decode(errors="replace"))
            broadcast(data, conn)
    except IOError:
        pass
    finally:
        with clients_lock:
            clients.remove(conn)
        conn.close()


def broadcast(data, sender):
    with clients_lock:
        targets = list(clients)
    for c in targets:
        if c is sender:
            continue
        try:
            send_message(c, data)
        except IOError:
            pass


clients = []
clients_lock = threading.Lock()

HOST = "0.0.0.0"
PORT = 8080

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()


while True:
    conn, addr = server.accept()
    threading.Thread(target=handle_client, args=(conn, addr)).start()