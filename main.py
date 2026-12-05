from server import create_tcp_socket

def main():
    with create_tcp_socket() as sock:
        print("TCP socket created successfully.")
        print(sock)

if __name__ == "__main__":
    main()