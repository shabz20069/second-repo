import socket
import threading
from datetime import datetime

class ChatServer:
    def __init__(self, host='127.0.0.1', port=5000):
        self.host = host
        self.port = port
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.clients = {}  # {client_socket: username}
        self.lock = threading.Lock()

    def log(self, message):
        with open("server.log", "a") as f:
            f.write(f"{datetime.now()} - {message}\n")
        print(message)

    def start(self):
        self.server.listen()
        self.log(f"Server started on {self.host}:{self.port}")

        try:
            while True:
                client_socket, address = self.server.accept()
                threading.Thread(target=self.handle_client, args=(client_socket,), daemon=True).start()
        except KeyboardInterrupt:
            self.shutdown()

    def broadcast(self, message, exclude_client=None):
        with self.lock:
            for client in list(self.clients.keys()):
                if client != exclude_client:
                    try:
                        client.send(message.encode())
                    except:
                        self.remove_client(client)

    def handle_client(self, client_socket):
        try:
            username = client_socket.recv(1024).decode().strip()

            if not username:
                client_socket.close()
                return

            with self.lock:
                if username in self.clients.values():
                    client_socket.send("Username already taken.".encode())
                    client_socket.close()
                    return

                self.clients[client_socket] = username

            self.log(f"{username} joined the chat")
            self.broadcast(f"{username} has joined the chat")

            while True:
                message = client_socket.recv(1024).decode().strip()

                if not message:
                    continue

                if message == "/quit":
                    break

                if message == "/users":
                    users = ", ".join(self.clients.values())
                    client_socket.send(f"Connected users: {users}".encode())
                    continue

                full_message = f"{username}: {message}"
                self.log(full_message)
                self.broadcast(full_message, exclude_client=client_socket)

        except Exception as e:
            self.log(f"Error: {e}")

        finally:
            self.remove_client(client_socket)

    def remove_client(self, client_socket):
        with self.lock:
            username = self.clients.pop(client_socket, None)

        if username:
            self.log(f"{username} left the chat")
            self.broadcast(f"{username} has left the chat")

        client_socket.close()

    def shutdown(self):
        self.log("Server shutting down...")
        with self.lock:
            for client in self.clients:
                client.close()
        self.server.close()


if __name__ == "__main__":
    server = ChatServer()
    

class ClientConnection:
    def __init__(self, socket, address):
        self.socket = socket
        self.address = address
        self.username = None
    def start(self):
        # Handle client connection and communication
        pass
    print("Starting server...")
    server.start()


import socket
import threading

class ChatClient:
    def __init__(self, host='127.0.0.1', port=5000):
        self.host = host
        self.port = port
        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def start(self):
        username = input("Enter your username: ").strip()

        if not username:
            print("Username cannot be empty.")
            return

        try:
            self.client.connect((self.host, self.port))
            self.client.send(username.encode())

            threading.Thread(target=self.receive_messages, daemon=True).start()

            while True:
                message = input()

                if not message.strip():
                    continue

                self.client.send(message.encode())

                if message == "/quit":
                    break

        except Exception as e:
            print(f"Connection error: {e}")
        finally:
            self.client.close()

    def receive_messages(self):
        while True:
            try:
                message = self.client.recv(1024).decode()
                if not message:
                    break
                print(message)
            except:
                print("Disconnected from server.")
                break


if __name__ == "__main__":
    client = ChatClient()
    client.start()

    class server:
        def __init__(self, host):
            self.host = host
        def start(self):
            # Start the server
            pass
        print("Server is running...")


    def CrashHandler():
        # Handle server crash
        pass
    print("Chat server is running...")
        
                     
