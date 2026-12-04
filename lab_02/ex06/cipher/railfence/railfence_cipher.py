class RailFenceCipher:
    def __init__(self) -> None:
        pass

    def encrypt_text(self, plain_text: str, key: int) -> str:
        rails = ["" for _ in range(key)]
        row = 0
        direction = 1

        for char in plain_text:
            rails[row] += char
            if row == 0:
                direction = 1
            elif row == key - 1:
                direction = -1
            row += direction

        return "".join(rails)

    def decrypt_text(self, cipher_text: str, key: int) -> str:
        n = len(cipher_text)
        if n == 0 or key <= 1:
            return cipher_text

        pattern = []
        row = 0
        direction = 1
        for _ in range(n):
            pattern.append(row)
            if row == 0:
                direction = 1
            elif row == key - 1:
                direction = -1
            row += direction

        counts = [pattern.count(r) for r in range(key)]
        rails = []
        idx = 0
        for count in counts:
            rails.append(list(cipher_text[idx : idx + count]))
            idx += count

        pointers = [0 for _ in range(key)]
        decrypted = []
        for r in pattern:
            decrypted.append(rails[r][pointers[r]])
            pointers[r] += 1

        return "".join(decrypted)