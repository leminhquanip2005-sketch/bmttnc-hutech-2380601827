class PlayFairCipher:
    def __init__(self) -> None:
        pass

    def create_playfair_matrix(self, key: str):
        key = key.replace("J", "I").upper()
        matrix = []
        used_chars = set()

        for char in key:
            if char.isalpha() and char not in used_chars:
                matrix.append(char)
                used_chars.add(char)

        for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
            if char not in used_chars:
                matrix.append(char)
                used_chars.add(char)

        return [matrix[i : i + 5] for i in range(0, 25, 5)]

    def preprocess_text(self, text: str) -> str:
        text = "".join(ch for ch in text.upper() if ch.isalpha()).replace("J", "I")
        prepared = []
        i = 0
        while i < len(text):
            a = text[i]
            if i + 1 < len(text):
                b = text[i + 1]
                if a == b:
                    prepared.extend([a, "X"])
                    i += 1
                else:
                    prepared.extend([a, b])
                    i += 2
            else:
                prepared.extend([a, "X"])
                i += 1
        return "".join(prepared)

    def find_position(self, matrix, letter: str):
        for row_idx, row in enumerate(matrix):
            if letter in row:
                return row_idx, row.index(letter)
        return None

    def encrypt_text(self, plain_text: str, key: str) -> str:
        matrix = self.create_playfair_matrix(key)
        prepared = self.preprocess_text(plain_text)
        result = []

        for i in range(0, len(prepared), 2):
            r1, c1 = self.find_position(matrix, prepared[i])
            r2, c2 = self.find_position(matrix, prepared[i + 1])

            if r1 == r2:
                result.append(matrix[r1][(c1 + 1) % 5])
                result.append(matrix[r2][(c2 + 1) % 5])
            elif c1 == c2:
                result.append(matrix[(r1 + 1) % 5][c1])
                result.append(matrix[(r2 + 1) % 5][c2])
            else:
                result.append(matrix[r1][c2])
                result.append(matrix[r2][c1])

        return "".join(result)

    def decrypt_text(self, cipher_text: str, key: str) -> str:
        matrix = self.create_playfair_matrix(key)
        cipher_text = "".join(ch for ch in cipher_text.upper() if ch.isalpha()).replace("J", "I")
        result = []

        for i in range(0, len(cipher_text), 2):
            r1, c1 = self.find_position(matrix, cipher_text[i])
            r2, c2 = self.find_position(matrix, cipher_text[i + 1])

            if r1 == r2:
                result.append(matrix[r1][(c1 - 1) % 5])
                result.append(matrix[r2][(c2 - 1) % 5])
            elif c1 == c2:
                result.append(matrix[(r1 - 1) % 5][c1])
                result.append(matrix[(r2 - 1) % 5][c2])
            else:
                result.append(matrix[r1][c2])
                result.append(matrix[r2][c1])

        return "".join(result)