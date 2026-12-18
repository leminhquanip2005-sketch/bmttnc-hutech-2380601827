import hashlib


def calculate_sha256(data: bytes) -> str:
    sha256_hash = hashlib.sha256()
    sha256_hash.update(data)
    return sha256_hash.hexdigest()


def main():
    input_string = input("Nhập chuỗi cần băm (SHA-256): ")
    sha256_digest = calculate_sha256(input_string.encode("utf-8"))
    print(f"Mã băm SHA-256 của '{input_string}' là: {sha256_digest}")


if __name__ == "__main__":
    main()