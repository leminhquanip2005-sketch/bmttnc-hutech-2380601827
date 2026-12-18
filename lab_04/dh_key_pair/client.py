
import socket
from cryptography.hazmat.primitives import serialization

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("localhost", 12346))


def recv_exact(sock, length):
    data = b""
    while len(data) < length:
        chunk = sock.recv(length - len(data))
        if not chunk:
            break
        data += chunk
    return data


try:
    # 1. Nhận tham số DH và public key từ Server
    param_len = int.from_bytes(recv_exact(client_socket, 4), "big")
    param_bytes = recv_exact(client_socket, param_len)
    parameters = serialization.load_pem_parameters(param_bytes)

    server_pub_len = int.from_bytes(recv_exact(client_socket, 4), "big")
    server_pub_bytes = recv_exact(client_socket, server_pub_len)
    server_public_key = serialization.load_pem_public_key(server_pub_bytes)

    # 2. Sinh cặp khóa của Client và gửi public key cho Server
    client_private_key = parameters.generate_private_key()
    client_public_key = client_private_key.public_key()

    client_pub_bytes = client_public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    client_socket.sendall(len(client_pub_bytes).to_bytes(4, "big") + client_pub_bytes)

    # 3. Tính shared secret
    shared_key = client_private_key.exchange(server_public_key)
    print("Shared key length (bytes):", len(shared_key))
    print("Shared key (hex prefix):", shared_key.hex()[:32] + "...")
finally:
    client_socket.close()