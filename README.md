EncryptedChat

A small chat in Python that I rewrote from scratch so I understand every part of it. server.py accepts clients over TCP and sends every message to everyone else, each client gets its own thread. client.py asks for your name, connects and then you just type. Messages show who wrote them and the time, and everyone sees when someone joins or leaves.

![Dana's window](docs/client-dana.png)

![Avi's window](docs/client-avi.png)

This is a short chat between two clients on the same computer. Each one sees the other's messages with the time, and their own messages are just what they typed.

![The server](docs/server.png)

The server window only shows who joined and who left, it doesn't print the messages.

protocol.py is how both sides talk. TCP is a stream, not separate messages, so one recv can return half a message or two of them glued together. Before every message I send its length in 4 bytes, and the other side reads exactly that many bytes.

rsa.py is my own RSA: it finds two random primes, makes the keys (e = random prime, checked with gcd so d exists) and encrypts text byte by byte. When a client connects, the server sends its public key and the client sends its own. The client encrypts with the server's key, the server decrypts it and encrypts it again for every other client with that client's key. So nothing goes over the network as plain text.

To run it you need Python 3.8 or newer, no extra libraries. Start the server with python server.py, then in another terminal (or a few) run python client.py. The client connects to 127.0.0.1:8080. To chat between computers, change HOST in client.py to the server's IP. Type exit to leave.

This is a learning project and it isn't secure, and I know where the holes are. The biggest one is that RSA here encrypts one byte at a time. There are only 256 possible bytes, so anyone with the public key can encrypt all of them, make a table and read every message. The same letter also always gives the same cipher. Real RSA encrypts bigger blocks with random padding (OAEP).

It's also not end to end. The server decrypts every message, so whoever runs the server reads everything. Public keys aren't checked, so someone in the middle can swap a key for their own. Real systems use certificates or compare key fingerprints. And the keys are tiny: P and Q are around 10^12 to 10^14, so N can be factored quickly, while real keys are 2048 bits or more.

Messages have no integrity check, so someone can change a message or send an old one again and nobody will notice. That needs a signature or a MAC. Metadata is visible too: who is connected, when they write and how long every message is. Anyone can connect, there's no login and no limits, so the server can be flooded with connections.

In real life all of this is solved with TLS. RSA (or ECDH) is only used to agree on a key, and the messages themselves are encrypted with AES.
