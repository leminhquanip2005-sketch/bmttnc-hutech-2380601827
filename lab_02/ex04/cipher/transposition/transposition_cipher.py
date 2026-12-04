import math


class TranspositionCipher:
    def __init__(self) -> None:
        pass

    def encrypt_text(self, plain_text: str, key: int) -> str:
        cipher_text = [""] * key
        for col in range(key):
            pointer = col
            while pointer < len(plain_text):
                cipher_text[col] += plain_text[pointer]
                pointer += key
        return "".join(cipher_text)

    def decrypt_text(self, cipher_text: str, key: int) -> str:
        num_of_cols = math.ceil(len(cipher_text) / key)
        num_of_rows = key
        num_of_shaded_boxes = (num_of_cols * num_of_rows) - len(cipher_text)
        plain_text = [""] * num_of_cols
        col = 0
        row = 0

        for symbol in cipher_text:
            plain_text[col] += symbol
            col += 1
            if (
                col == num_of_cols
                or (col == num_of_cols - 1 and row >= num_of_rows - num_of_shaded_boxes)
            ):
                col = 0
                row += 1

        return "".join(plain_text)