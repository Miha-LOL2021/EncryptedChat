import json
import struct
from rsa import encrypt, decrypt


def send_message(sock, data):
    length = struct.pack("!I", len(data))
    sock.sendall(length + data)


def recv_exact(sock, n):
    buf = b""
    while len(buf) < n:
        chunk = sock.recv(n - len(buf))
        if chunk == b"":
            return None
        buf += chunk
    return buf


def recv_message(sock):
    header = recv_exact(sock, 4)
    if header is None:
        return None
    length = struct.unpack("!I", header)[0]
    if length > 65536:
        return None
    msg = recv_exact(sock, length)
    return msg


def send_encrypted(sock, text, key):
    send_message(sock, json.dumps(encrypt(text, key)).encode())


def recv_encrypted(sock, private_key):
    raw = recv_message(sock)
    if raw is None:
        return None
    return decrypt(json.loads(raw.decode()), private_key)