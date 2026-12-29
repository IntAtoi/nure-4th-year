import socket

HOST = "127.0.0.1"  # локальний комп'ютер
PORT = 65432        # порт, який слухає сервер

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Сервер чекає на з'єднання на {HOST}:{PORT}")
    conn, addr = s.accept()
    with conn:
        print(f"Підключився клієнт: {addr}")
        while True:
            data = conn.recv(1024)
            if not data:  # клієнт закрив з'єднання
                break
            print(f"Отримано: {data.decode('utf-8', errors='replace')}")
            conn.sendall(data)  # повертаємо ті самі дані
