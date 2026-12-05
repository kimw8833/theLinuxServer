import socket

from server import create_tcp_socket

def test_create_tcp_socket():
    with create_tcp_socket() as sock:
        # Check that the socket is a TCP socket
        assert isinstance(sock, socket.socket)
        # Check that the socket is using the correct address family and socket type which supports IPv4 and TCP
        assert sock.family == socket.AF_INET
        # Check that the socket is using the correct socket type for TCP
        assert sock.type == socket.SOCK_STREAM