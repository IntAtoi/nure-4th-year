import socket

HOST = "127.0.0.1"
PORT = 65432


def run_persistent_server(host: str = HOST, port: int = PORT) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((host, port))
        server_socket.listen()
        print(f"Постійний echo-сервер запущено на {host}:{port} (Ctrl+C для виходу)")

        try:
            while True:
                conn, addr = server_socket.accept()
                with conn:
                    print(f"\n[+] Нове з'єднання: {addr}")
                    while True:
                        data = conn.recv(1024)
                        if not data:
                            break
                        print(f"[{addr}] Отримано: {data.decode('utf-8', errors='replace')!r}")
                        conn.sendall(data)
                    print(f"[-] З'єднання з {addr} закрито")
        except KeyboardInterrupt:
            print("\nСервер зупинено користувачем.")


if __name__ == "__main__":
    run_persistent_server()
