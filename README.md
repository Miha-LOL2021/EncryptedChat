EncryptedChat

A small chat in Python that I rewrote from scratch so I understand every part of it. Server.py accepts clients over TCP and sends every message to everyone else, each client gets its own thread. Client.py asks for your name, connects and then you just type. Messages show who wrote them and the time, and everyone sees when someone joins or leaves.

protocol.py is how both sides talk. TCP is a stream, not separate messages, so one recv can return half a message or two of them glued together. Before every message I send its length in 4 bytes, and the other side reads exactly that many bytes.

rsa.py is my own RSA: it finds two random primes, makes the keys (e = random prime, checked with gcd so d exists) and encrypts text byte by byte. When a client connects, the server sends its public key and the client sends its own. The client encrypts with the server's key, the server decrypts it and encrypts it again for every other client with that client's key. So nothing goes over the network as plain text.

To run it you need Python 3.8 or newer, no extra libraries. Start the server with python Server.py, then in another terminal (or a few) run python Client.py. The client connects to 127.0.0.1:8080. To chat between computers, change HOST in Client.py to the server's IP. Type exit to leave.

This is a learning project and it isn't secure. Things I know about:

- RSA here encrypts one byte at a time. There are only 256 possible bytes, so anyone with the public key can encrypt all of them, make a table and read every message. The same letter also always gives the same cipher. Real RSA encrypts bigger blocks with random padding (OAEP).
- It's not end to end. The server decrypts every message, so whoever runs the server reads everything.
- No protection from a man in the middle. Public keys aren't checked, so someone in the middle can swap a key for their own. Real systems use certificates or compare key fingerprints.
- The keys are tiny. P and Q are around 10^12 to 10^14, so N can be factored quickly. Real keys are 2048 bits or more.
- Messages have no integrity check. Someone can change a message or send an old one again and nobody will notice. That needs a signature or a MAC.
- Metadata is visible: who is connected, when they write and how long every message is, because the length goes in plain text.
- Anyone can connect, there's no login and no limits, so the server can be flooded with connections.

In real life all of this is solved with TLS. RSA (or ECDH) is only used to agree on a key, and the messages themselves are encrypted with AES.
