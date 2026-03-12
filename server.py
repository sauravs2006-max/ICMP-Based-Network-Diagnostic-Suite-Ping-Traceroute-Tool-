import socket
import threading
import subprocess
import ssl

HOST = "0.0.0.0"
PORT = 5000

def run_ping(host):
    try:
        result = subprocess.getoutput(f"ping -n 4 {host}")
        return result
    except:
        return "Ping failed"

def run_trace(host):
    try:
        result = subprocess.getoutput(f"tracert {host}")
        return result
    except:
        return "Traceroute failed"

def handle_client(conn, addr):
    print(f"[CONNECTED] {addr}")

    while True:
        try:
            data = conn.recv(4096).decode()

            if not data:
                break

            print(f"[REQUEST] {addr} -> {data}")

            command = data.split()

            if command[0] == "PING":
                response = run_ping(command[1])

            elif command[0] == "TRACE":
                response = run_trace(command[1])

            else:
                response = "Invalid command"

            conn.send(response.encode())

        except:
            break

    print(f"[DISCONNECTED] {addr}")
    conn.close()


def start_server():

    context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
    context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(5)

    print(f"[SERVER RUNNING] {HOST}:{PORT}")

    while True:
        conn, addr = server.accept()
        secure_conn = context.wrap_socket(conn, server_side=True)

        thread = threading.Thread(target=handle_client, args=(secure_conn, addr))
        thread.start()


start_server()