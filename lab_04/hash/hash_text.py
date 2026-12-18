import hashlib


def main():
    text = input("Enter text to hash: ").encode("utf-8")

    print("MD5      :", hashlib.md5(text).hexdigest())
    print("SHA-1    :", hashlib.sha1(text).hexdigest())
    print("SHA-256  :", hashlib.sha256(text).hexdigest())
    print("SHA-512  :", hashlib.sha512(text).hexdigest())


if __name__ == "__main__":
    main()