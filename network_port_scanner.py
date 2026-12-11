import socket

def scan_port(host, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)
            result = sock.connect_ex((host, port))

            if result == 0:
                print(f"Port {port}: OPEN")
            else:
                print(f"Port {port}: CLOSED or FILTERED")

    except socket.error as error:
        print(f"Error scanning port {port}: {error}")


def main():
    host = "127.0.0.1"

    ports = [21, 22, 80, 443, 3306, 8080]

    print("Python Network Port Scanner")
    print(f"Scanning host: {host}")
    print("-" * 30)

    for port in ports:
        scan_port(host, port)


if __name__ == "__main__":
    main()