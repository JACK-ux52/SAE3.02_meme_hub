import socket
import threading
from search_engine import search
import config

users = []

def discussion(connection: socket.socket, address: str):
    abrupt = False
    try:
        while True:
            client_msg = connection.recv(config.BUFFER_SIZE).decode("utf8")
            if not client_msg:
                abrupt = True
                break
            if client_msg == config.ENDING_MSG:
                break

            print(f"[Client {address[0]}:{address[1]}] {client_msg}")
            server_msg = search(client_msg)
            connection.send(server_msg.encode("utf8"))
    except (ConnectionResetError, BrokenPipeError, OSError):
        abrupt = True
    finally:
        remove(connection, address, abrupt)


def remove(connection: socket.socket, address: str, abrupt: bool = False):
    if connection in users:
        users.remove(connection)

    if abrupt:
        print(f"[Server] Client {address[0]}:{address[1]} disconnected abruptly.")
    else:
        print(f"[Server] Client {address[0]}:{address[1]} has been disconnected.")

    connection.close()
    if not users:
        disconnect()

def disconnect():
    """After ask a question, disconnect or not the server
    """
    ending_srv = input("[Server] Do you want to stop the server ? (end for whom): ")   
    if ending_srv != config.END_PASS:
        print("[Server] Waiting for another customer")
    else:
        stop_event.set()

def server():
    """Main process: receive client's connections and start a new thread for each one to handle their messages
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s :
        s.bind((config.SERVER_HOST, config.SERVER_PORT))
        print ("[Server] Server waiting for a connection")
        s.listen(1)
        s.settimeout(config.ACCEPT_TIMEOUT)
        while not stop_event.is_set():
            try :
                 connection, address = s.accept()
            except socket.timeout:
                continue
            print(f"[Server] Client {address[0]}:{address[1]} has just connected")
            users.append(connection)
            server_msg = f"You're connected to the server. What is your message ?" + \
                f"({config.ENDING_MSG} for whom)"
            connection.send(server_msg.encode("utf-8"))
            threading.Thread(target=discussion, args=[connection, address]).start()

if __name__ == "__main__":
    stop_event = threading.Event()
    server()