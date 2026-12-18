import hashlib


def blake2(message: bytes) -> bytes:
    blake2_hash = hashlib.blake2b(digest_size=64)
    blake2_hash.update(message)
    return blake2_hash.digest()


def main():
    input_string = input("Nhập chuỗi văn bản: ")
    message_bytes = input_string.encode("utf-8")
    hashed_value = blake2(message_bytes)

    print(f"Chuỗi văn bản: {input_string}")
    print(f"BLAKE2b hash (hex): {hashed_value.hex()}")


if __name__ == "__main__":
    main()