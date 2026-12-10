# EncryptedChat

A simple chat in Python. `Server.py` accepts clients over TCP and sends every message to everyone else, one thread per client. `Client.py` connects, asks for your name, and then you just type.

`RSA_Encryption.py` is a small RSA implementation: it generates two primes, makes the keys and encrypts a string byte by byte. It's not connected to the chat yet, so right now messages go over the network as plain text. Hooking it up is the next step.

## How to run

You need Python 3.8 or newer, no extra libraries.

```
python Server.py
```

Then, in another terminal (or a few):

```
python Client.py
```

By default the client connects to `127.0.0.1:12345`. To chat between computers, change `SERVER_HOST` in `Client.py` to the server's IP. Type `exit` to leave.

## Known issues

- The client list is shared between threads without a lock.
- The code assumes one `recv` is one message. TCP is a stream, so long or fast messages can get split or glued together.
- Key generation doesn't check that gcd(E, T) == 1, so sometimes it can't find D.
- Encrypting each byte separately with small primes is textbook RSA. It's fine for learning, but it isn't secure.

What I want to do next: length-prefixed messages, a lock around the client list, a key exchange when a client connects, and then encrypt the messages.
