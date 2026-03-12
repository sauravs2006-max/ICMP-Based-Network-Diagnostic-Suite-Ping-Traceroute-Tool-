import socket
import ssl

HOST = "127.0.0.1"
PORT = 5000

context = ssl._create_unverified_context()

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
secure_sock = context.wrap_socket(sock, server_hostname=HOST)

secure_sock.connect((HOST, PORT))

print("Connected to diagnostic server")

while True:

    cmd = input("Enter command (PING/TRACE or exit): ")

    if cmd == "exit":
        break

    secure_sock.send(cmd.encode())

    response = secure_sock.recv(65536).decode()

    print(response)

secure_sock.close()