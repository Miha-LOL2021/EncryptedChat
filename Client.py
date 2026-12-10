import socket
import threading

# ==================
# Configuration
# ==================
# IP address of the server (must match the server's IP)
SERVER_HOST = '127.0.0.1'  # Change to the server's IP address (e.g., '0.0.0.0' if running locally)
SERVER_PORT = 12345         # Must match the server's port
BUFFER_SIZE = 1024          # Size of data to be received at once

# ==================
# Client setup
# ==================
def send_messages():
    while True:
        message = input()
        if message.lower() == 'exit':
            client_socket.close()
            break
        client_socket.send(f"{message}".encode('utf-8'))

# ==================
# Receive messages from the server
# ==================
def receive_messages():
    while True:
        try:
            message = client_socket.recv(BUFFER_SIZE).decode('utf-8')
            print(message)
        except:
            print("Connection closed by the server.")
            client_socket.close()
            break

# ==================
# Main client setup
# ==================
if __name__ == "__main__":
    # Create a socket object
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Connect to the server
    client_socket.connect((SERVER_HOST, SERVER_PORT))

    # Prompt the user for their name
    name = input("Enter your name: ")
    client_socket.send(name.encode('utf-8'))

    # Start threads for sending and receiving messages
    send_thread = threading.Thread(target=send_messages)
    receive_thread = threading.Thread(target=receive_messages)

    send_thread.start()
    receive_thread.start()

    # Wait for threads to finish
    send_thread.join()
    receive_thread.join()