import socket
import sys

HOST = "127.0.0.1"
PORT = 65432


def run_echo_client(
    message: str = "Привіт, сервер!", host: str = HOST, port: int = PORT
) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((host, port))
        client_socket.sendall(message.encode("utf-8"))
        response = client_socket.recv(1024)

    print(f"Відправлено: {message!r}")
    print(f"Отримано у відповідь: {response.decode('utf-8')!r}")


if __name__ == "__main__":
    msg = sys.argv[1] if len(sys.argv) > 1 else "Привіт, сервер!"
    run_echo_client(message=msg)
