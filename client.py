import socket
import config

def client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        print (f"[Client] Connecting to the Server {config.SERVER_HOST}:{config.SERVER_PORT}...")
        s.connect((config.SERVER_HOST, config.SERVER_PORT))
        print(f"[Client] Established connection with {config.SERVER_HOST}:{config.SERVER_PORT}")
        client_prompt = f"[Client {s.getsockname()[0]}:{s.getsockname()[1]} (Vous)] "
        welcome_msg = s.recv(config.BUFFER_SIZE).decode("utf-8")
        print(f"[Server] {welcome_msg}")
        client_msg = ""
        while client_msg != config.ENDING_MSG:
            client_msg = input("[Client] ")
            s.send(client_msg.encode("utf-8"))
            if client_msg == config.ENDING_MSG:
                break
            server_msg = s.recv(config.BUFFER_SIZE).decode("utf-8")
            print(f"[Server] {server_msg}")
        s.close()
        print(f"[Client] End of connection.")

if __name__ == "__main__":
    client()