import socket, threading

# Global variable that mantain client's connections
connections = []

def handle_user_connection(connection: socket.socket, address: str) -> None:
    '''
        Get user connection in order to keep receiving their messages and
        sent to others users/connections.
    '''
    while True:
        try:
            # Get client message
            msg = connection.recv(1024)

            if msg:
                print(f'{address[0]}:{address[1]} - {msg.decode()}')
                
                msg_to_send = f'From {address[0]}:{address[1]} - {msg.decode()}'
                broadcast(msg_to_send, connection)
            else:
                remove_connection(connection)
                break

        except Exception as e:
            print(f'Error to handle user connection: {e}')
            remove_connection(connection)
import socket, threading

# Global variable that mantain client's connections
connections = []

def handle_user_connection(connection: socket.socket, address: str) -> None:
    '''
        Get user connection in order to keep receiving their messages and
        sent to others users/connections.
    '''
    while True:
        try:
            # Get client message
            msg = connection.recv(1024)

            if msg:
                print(f'{address[0]}:{address[1]} - {msg.decode()}')
                
            break


def broadcast(message: str, connection: socket.socket) -> None:
    '''
        Broadcast message to all users connected to the server
    '''
    for client_conn in connections:
        if client_conn != connection:
            try:
                client_conn.send(message.encode())
            except Exception as e:
                print(f'Error broadcasting message: {e}')
                remove_connection(client_conn)


def remove_connection(conn: socket.socket) -> None:
    '''
        Remove specified connection from connections list
    '''
    if conn in connections:
        conn.close()
def send_from_server() -> None:
    '''
        Allow server to send messages to all clients
    '''
    while True:
        try:
            msg = input()
            if msg:
                broadcast(f'[SERVER]: {msg}', None)
        except Exception as e:
            print(f'Error sending message from server: {e}')
            break


def server() -> None:
    '''
        Main process that receive client's connections and start a new thread
        to handle their messages
    '''
    LISTENING_PORT = 65435
    
    try:
        socket_instance = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket_instance.bind(('', LISTENING_PORT))
        socket_instance.listen(4)

        print('Server running!')

        threading.Thread(target=send_from_server).start()
        
        while True:
            socket_connection, address = socket_instance.accept()
            connections.append(socket_connection)

            threading.Thread(
                target=handle_user_connection,
                args=[socket_connection, address]
            ).start()
except Exception as e:
        print(f'An error has occurred when instancing socket: {e}')
    finally:
        if len(connections) > 0:
            for conn in connections:
                remove_connection(conn)

        socket_instance.close()


if __name__ == "__main__":
    server()
