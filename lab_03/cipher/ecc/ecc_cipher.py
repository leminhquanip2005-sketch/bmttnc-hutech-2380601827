import os
import ecdsa


class ECCCipher:
    def __init__(self):
        self.keys_dir = os.path.join(os.path.dirname(__file__), "keys")
        self.private_key_path = os.path.join(self.keys_dir, "privateKey.pem")
        self.public_key_path = os.path.join(self.keys_dir, "publickey.pem")
        if not os.path.exists(self.keys_dir):
            os.makedirs(self.keys_dir)

    def generate_keys(self):
        sk = ecdsa.SigningKey.generate()
        vk = sk.get_verifying_key()
        with open(self.private_key_path, "wb") as p:
            p.write(sk.to_pem())
        with open(self.public_key_path, "wb") as p:
            p.write(vk.to_pem())

    def load_keys(self):
        with open(self.private_key_path, "rb") as p:
            sk = ecdsa.SigningKey.from_pem(p.read())
        with open(self.public_key_path, "rb") as p:
            vk = ecdsa.VerifyingKey.from_pem(p.read())
        return sk, vk

    def sign(self, message, key):
        return key.sign(message.encode("utf-8"))

    def verify(self, message, signature, key=None):
        _, vk = self.load_keys()
        verifying_key = key if key is not None else vk
        try:
            return verifying_key.verify(signature, message.encode("utf-8"))
        except ecdsa.BadSignatureError:
            return False