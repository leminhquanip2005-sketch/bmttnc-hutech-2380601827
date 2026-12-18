import hashlib


def calculate_sha512(data: bytes) -> str:
    sha512_hash = hashlib.sha512()
    sha512_hash.update(data)
    return sha512_hash.hexdigest()


def main():
    input_string = input("Nhập chuỗi cần băm (SHA-512): ")
    sha512_digest = calculate_sha512(input_string.encode("utf-8"))
    print(f"Mã băm SHA-512 của '{input_string}' là: {sha512_digest}")


if __name__ == "__main__":
    main()