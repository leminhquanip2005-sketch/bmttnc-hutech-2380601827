import socket
from cryptography.hazmat.primitives.asymmetric import dh
from cryptography.hazmat.primitives import serialization

# 1. Tạo tham số Diffie-Hellman (dùng 2048-bit cho an toàn)
parameters = dh.generate_parameters(generator=2, key_size=2048)

# 2. Sinh cặp khóa của Server
server_private_key = parameters.generate_private_key()
server_public_key = server_private_key.public_key()

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("localhost", 12346))
server_socket.listen(1)

print("DH Server listening on localhost:12346...")
conn, addr = server_socket.accept()
print(f"Connected with {addr}")

try:
    # Gửi tham số DH và public key của Server cho Client
    param_bytes = parameters.parameter_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.ParameterFormat.PKCS3,
    )
    conn.sendall(len(param_bytes).to_bytes(4, "big") + param_bytes)

    server_pub_bytes = server_public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    conn.sendall(len(server_pub_bytes).to_bytes(4, "big") + server_pub_bytes)

    # Nhận public key của Client
    client_pub_len = int.from_bytes(conn.recv(4), "big")
    client_pub_bytes = b""
    while len(client_pub_bytes) < client_pub_len:
        chunk = conn.recv(client_pub_len - len(client_pub_bytes))
        if not chunk:
            break
        client_pub_bytes += chunk

    client_public_key = serialization.load_pem_public_key(client_pub_bytes)

    # Tính shared secret
    shared_key = server_private_key.exchange(client_public_key)
    print("Shared key length (bytes):", len(shared_key))
    print("Shared key (hex prefix):", shared_key.hex()[:32] + "...")
finally:
    conn.close()
    server_socket.close()