import hashlib


def hash_file(file_path: str, algorithm: str = "sha256") -> str:
    hash_func = hashlib.new(algorithm)
    with open(file_path, "rb") as f:
        while True:
            chunk = f.read(4096)
            if not chunk:
                break
            hash_func.update(chunk)
    return hash_func.hexdigest()


def main():
    file_path = input("Nhập đường dẫn file cần băm: ").strip().strip('"')
    algorithm = input("Nhập thuật toán (md5, sha1, sha256, sha512, blake2b): ").strip().lower()

    try:
        digest = hash_file(file_path, algorithm)
        print(f"Mã băm {algorithm.upper()} của file '{file_path}' là: {digest}")
    except FileNotFoundError:
        print("Không tìm thấy file.")
    except ValueError:
        print("Thuật toán băm không hợp lệ.")


if __name__ == "__main__":
    main()