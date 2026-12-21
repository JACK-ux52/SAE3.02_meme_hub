import socket
import threading

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 52300
ENDING_MSG = "q"
BUFFER_SIZE = 1024

def handle_server_msg(connection: socket.socket, client_prompt: str) -> None:
 """
 Receive and print messages sent by the server
 while the client is connected
 """
 while True:
    try:
       server_msg = connection.recv(BUFFER_SIZE).decode("utf-8")
       print(f"\n[Server] {server_msg}", end="")
    except:
        break

def client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        print (f"[Client] Connecting to the Server {SERVER_HOST}:{SERVER_PORT}...")
        s.connect((SERVER_HOST, SERVER_PORT))
        print(f"[Client] Established connection with {SERVER_HOST}:{SERVER_PORT}")
        client_prompt = f"[Client {s.getsockname()[0]}:{s.getsockname()[1]} (Vous)] "
        threading.Thread(target=handle_server_msg, args=[s, client_prompt]).start()
        client_msg=""
        while client_msg != ENDING_MSG:
            client_msg = input("[Client] ")
            s.send(client_msg.encode("utf-8"))
        s.close()
        print(f"[Client] End of connection.")

if __name__ == "__main__":
    client()