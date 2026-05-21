# ============================================================
# TOPIC 21: SOCKETS — Network Programming Basics
# ============================================================
# Sockets are the foundation of network communication.
# They let programs talk to each other over a network.
# ============================================================

import socket
import threading

# ------------------------------------------------------------
# 21.1 SOCKET BASICS
# ------------------------------------------------------------

# Get local IP:
hostname = socket.gethostname()
local_ip = socket.gethostbyname(hostname)
print(f"Hostname: {hostname}")
print(f"Local IP: {local_ip}")

# ------------------------------------------------------------
# 21.2 TCP CLIENT
# ------------------------------------------------------------

def tcp_client(host, port, message):
    """Send a message to a TCP server."""
    # Create socket:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Connect to server:
        client.connect((host, port))
        print(f"Connected to {host}:{port}")

        # Send data:
        client.send(message.encode())
        print(f"Sent: {message}")

        # Receive response:
        response = client.recv(4096).decode()
        print(f"Received: {response}")

    finally:
        client.close()

# ------------------------------------------------------------
# 21.3 TCP SERVER
# ------------------------------------------------------------

def tcp_server(host, port):
    """Simple TCP server that echoes messages."""
    # Create socket:
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        # Bind to address:
        server.bind((host, port))
        server.listen(5)  # Max 5 pending connections
        print(f"Server listening on {host}:{port}")

        while True:
            # Accept connection:
            client, addr = server.accept()
            print(f"Connection from {addr}")

            # Handle in a thread:
            thread = threading.Thread(target=handle_client, args=(client,))
            thread.start()

    except KeyboardInterrupt:
        print("\nServer shutting down")
    finally:
        server.close()

def handle_client(client):
    """Handle a client connection."""
    try:
        while True:
            data = client.recv(4096)
            if not data:
                break

            message = data.decode()
            print(f"Received: {message}")

            # Echo back:
            response = f"Echo: {message}"
            client.send(response.encode())

    finally:
        client.close()

# ------------------------------------------------------------
# 21.4 UDP COMMUNICATION
# ------------------------------------------------------------

def udp_server(host, port):
    """Simple UDP server."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((host, port))
    print(f"UDP server on {host}:{port}")

    while True:
        data, addr = sock.recvfrom(4096)
        print(f"From {addr}: {data.decode()}")
        sock.sendto(b"Got it!", addr)

def udp_client(host, port, message):
    """Send UDP message."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.sendto(message.encode(), (host, port))
    response, _ = sock.recvfrom(4096)
    print(f"Response: {response.decode()}")
    sock.close()

# ------------------------------------------------------------
# 21.5 PRACTICAL PATTERNS
# ------------------------------------------------------------

# Pattern 1: Port scanner
def scan_port(host, port, timeout=1):
    """Check if a port is open."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except:
        return False

# Pattern 2: Get service name
def get_service(port):
    """Get service name for a port."""
    try:
        return socket.getservbyport(port)
    except:
        return "unknown"

# ------------------------------------------------------------
# 21.6 RUNNING SERVER AND CLIENT
# ------------------------------------------------------------

# Uncomment to test (run server in one terminal, client in another):

# Start server in background:
# server_thread = threading.Thread(target=tcp_server, args=("127.0.0.1", 8888), daemon=True)
# server_thread.start()
# import time
# time.sleep(0.5)

# Send a message:
# tcp_client("127.0.0.1", 8888, "Hello Server!")
# tcp_client("127.0.0.1", 8888, "How are you?")
