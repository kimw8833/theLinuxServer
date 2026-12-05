import socket

def create_tcp_socket():
    """Create a TCP socket."""    
    return socket.socket(socket.AF_INET, socket.SOCK_STREAM)