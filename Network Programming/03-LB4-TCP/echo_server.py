import socket

HOST = "127.0.0.1"
PORT = 65432


def run_echo_server(host: str = HOST, port: int = PORT) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((host, port))
        server_socket.listen()
        print(f"Echo-сервер запущено на {host}:{port}. Очікування підключення...")

        conn, addr = server_socket.accept()
        with conn:
            print(f"Підключився клієнт: {addr}")
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                print(f"Отримано від {addr}: {data!r}")
                conn.sendall(data)

        print("Клієнт відключився. Роботу базового сервера завершено.")


if __name__ == "__main__":
    run_echo_server()
