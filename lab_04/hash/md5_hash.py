import hashlib


def calculate_md5(data: bytes) -> str:
    md5_hash = hashlib.md5()
    md5_hash.update(data)
    return md5_hash.hexdigest()


def main():
    input_string = input("Nhập chuỗi cần băm (MD5): ")
    md5_digest = calculate_md5(input_string.encode("utf-8"))
    print(f"Mã băm MD5 của '{input_string}' là: {md5_digest}")


if __name__ == "__main__":
    main()