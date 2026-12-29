import socket

HOST = "127.0.0.1"
PORT = 65432

message = input("Введіть повідомлення: ") or "Привіт, сервер!"
data = message.encode("utf-8")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall(data)


    response = b""
    while len(response) < len(data):
        chunk = s.recv(1024)
        if not chunk:
            break
        response += chunk

print(f"Відповідь сервера: {response.decode('utf-8')}")
