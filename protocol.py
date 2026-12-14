import struct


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
