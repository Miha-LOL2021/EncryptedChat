import socket
import threading

# ==================
# Configuration
# ==================
# IP address to bind the server (use 0.0.0.0 to listen on all network interfaces)
HOST = '0.0.0.0'  # Change to '127.0.0.1' if only local connections are needed
PORT = 12345       # Port number the server will use
BUFFER_SIZE = 1024  # Size of data to be received at once
MAX_CLIENTS = 5     # Maximum number of clients allowed to connect

# ==================
# Global variables
# ==================
clients = []  # List to keep track of connected client sockets
client_names = {}  # Dictionary to map client sockets to their names

# ==================
# Server setup
# ==================
def start_server():
    # Create a socket object
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Bind the socket to the host and port
    server_socket.bind((HOST, PORT))

    # Allow the server to accept multiple clients
    server_socket.listen(MAX_CLIENTS)
    print(f"Server started on {HOST}:{PORT}. Listening for connections...")

    # Accept new connections in a loop
    while True:
        client_socket, client_address = server_socket.accept()
        print(f"New connection from {client_address}")

        # Start a new thread to handle the client
        threading.Thread(target=handle_client, args=(client_socket,)).start()

# ==================
# Handle client communication
# ==================
def handle_client(client_socket):
    try:
        # Receive the client's name (first message)
        name = client_socket.recv(BUFFER_SIZE).decode('utf-8').strip()
        client_names[client_socket] = name
        clients.append(client_socket)
        print(f"Client '{name}' connected.")

        # Broadcast the message that a new client has joined
        broadcast(f"{name} has joined the chat.", client_socket)

        # Keep receiving messages from the client
        while True:
            message = client_socket.recv(BUFFER_SIZE).decode('utf-8').strip()

            if not message:
                break

            # Broadcast the message to all other clients
            broadcast(f"{name}: {message}", client_socket)

    except Exception as e:
        print(f"Error with client '{name}': {e}")
    finally:
        # If client disconnects, remove them from the list
        if client_socket in clients:
            clients.remove(client_socket)
            del client_names[client_socket]
            print(f"Client '{name}' disconnected.")
            broadcast(f"{name} has left the chat.", client_socket)

# ==================
# Broadcast message to all clients except the sender
# ==================
def broadcast(message, sender_socket):
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message.encode('utf-8'))
            except:
                # If sending fails, remove the client
                client.close()
                if client in clients:
                    clients.remove(client)
                    del client_names[client]

# ==================
# Run the server
# ==================
if __name__ == "__main__":
    start_server()