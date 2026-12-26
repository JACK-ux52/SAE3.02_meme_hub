import socket
import threading
import search_engine
import config

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 52300
ENDING_MSG = "q"
BUFFER_SIZE = 1024
END_PASS = "end"
ACCEPT_TIMEOUT = 1.0

users = []

def discussion(connection: socket.socket, address: str):
    """_summary_

    Args:
        connection (socket.socket): _description_
        address (str): _description_
    """
    client_msg =""
    while client_msg != ENDING_MSG:
        client_msg = connection.recv(BUFFER_SIZE).decode("utf8")
        if client_msg == ENDING_MSG:
            break
        print(f"[Client {address[0]}:{address[1]}] {client_msg}")
        server_msg = client_msg
        connection.send(server_msg.encode("utf8"))
    remove(connection, address)

def remove(connection: socket.socket, address: str):
    """ Remove a client connection (He/she has typed ENDING_MSG)

    Args:
        connection (socket.socket): _description_
        address (str): _description_
    """
    users.remove(connection)
    print(f"[Serveur] Client {address[0]}:{address[1]} has been disconnected.")
    connection.close()
    disconnect()

def disconnect():
    """After ask a question, disconnect or not the server
    """
    ending_srv = input("[Server] Do you want to stop the server ? (end for whom): ")   
    if ending_srv != END_PASS:
        print("[Server] Waiting for another customer")
    else:
        stop_event.set()

def server():
    """Main process: receive client's connections and start a new thread for each one to handle their messages
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s :
        s.bind((SERVER_HOST, SERVER_PORT))
        print ("[Server] Server waiting for a connection")
        s.listen(1)
        s.settimeout(ACCEPT_TIMEOUT)
        while not stop_event.is_set():
            try :
                 connection, address = s.accept()
            except socket.timeout:
                continue
            print(f"[Server] Client {address[0]}:{address[1]} has just connected")
            users.append(connection)
            server_msg = f"You're connected to the server. What is your message ?" +\
                f" ({ENDING_MSG} for whom)"
            connection.send(server_msg.encode("utf-8"))
            threading.Thread(target=discussion, args=[connection, address]).start()

if __name__ == "__main__":
    stop_event = threading.Event()
    server()