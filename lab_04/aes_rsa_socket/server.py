import socket
import threading
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("localhost", 12345))
server_socket.listen(5)

server_key = RSA.generate(2048)
clients = []
clients_lock = threading.Lock()


def encrypt_message(key, message):
    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(message.encode("utf-8"), AES.block_size))
    return cipher.iv + ciphertext


def decrypt_message(key, encrypted_message):
    iv = encrypted_message[: AES.block_size]
    ciphertext = encrypted_message[AES.block_size :]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_message = unpad(cipher.decrypt(ciphertext), AES.block_size)
    return decrypted_message.decode("utf-8")


def handle_client(client_socket, client_address):
    print(f"Connected with {client_address}")
    aes_key = None
    try:
        client_socket.send(server_key.publickey().export_key(format="PEM"))
        client_received_key = RSA.import_key(client_socket.recv(4096))

        aes_key = get_random_bytes(16)
        cipher_rsa = PKCS1_OAEP.new(client_received_key)
        encrypted_aes_key = cipher_rsa.encrypt(aes_key)
        client_socket.send(encrypted_aes_key)

        with clients_lock:
            clients.append((client_socket, aes_key))

        while True:
            try:
                encrypted_message = client_socket.recv(4096)
            except (ConnectionResetError, ConnectionAbortedError, OSError):
                break

            if not encrypted_message:
                break

            decrypted_message = decrypt_message(aes_key, encrypted_message)
            print(f"Received from {client_address}: {decrypted_message}")

            if decrypted_message == "exit":
                break

            with clients_lock:
                for client, key in list(clients):
                    if client != client_socket:
                        try:
                            encrypted = encrypt_message(key, decrypted_message)
                            client.send(encrypted)
                        except OSError:
                            pass
    except (ConnectionResetError, ConnectionAbortedError, OSError):
        pass
    finally:
        with clients_lock:
            if aes_key is not None and (client_socket, aes_key) in clients:
                clients.remove((client_socket, aes_key))
        try:
            client_socket.close()
        except OSError:
            pass
        print(f"Connection with {client_address} closed")


print("Server listening on localhost:12345...")
try:
    while True:
        client_socket, client_address = server_socket.accept()
        client_thread = threading.Thread(
            target=handle_client, args=(client_socket, client_address), daemon=True
        )
        client_thread.start()
except KeyboardInterrupt:
    print("\nServer shutting down...")
finally:
    server_socket.close()