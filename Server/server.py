
import socket
import threading

HOST = "0.0.0.0"
PORT = 5050

clients = []
lock = threading.Lock()


def handle_client(client, address):
    print(f"Connected: {address}")

    try:
        while True:
            data = client.recv(4096)

            if not data:
                break

            message = data.decode("utf-8", errors="replace")
            print(f"Message from {address}: {message}")

    except OSError:
        pass

    finally:
        with lock:
            if client in clients:
                clients.remove(client)

        client.close()
        print(f"Disconnected: {address}")


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)

    print(f"MyPhoneBridge Server running on port {PORT}")

    try:
        while True:
            client, address = server.accept()

            with lock:
                clients.append(client)

            thread = threading.Thread(
                target=handle_client,
                args=(client, address),
                daemon=True
            )
            thread.start()

    except KeyboardInterrupt:
        print("Server stopped.")

    finally:
        server.close()


if __name__ == "__main__":
    start_server()
