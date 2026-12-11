from flask import Flask, request, jsonify

app = Flask(__name__)


def caesar(text: str, key: int) -> str:
    result = []
    shift = key % 26
    for ch in text:
        if "a" <= ch <= "z":
            result.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= ch <= "Z":
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
        else:
            result.append(ch)
    return "".join(result)


@app.post("/api/caesar/encrypt")
def api_encrypt():
    data = request.get_json(silent=True) or {}
    plain_text = str(data.get("plain_text", ""))
    key = int(data.get("key", 0))
    return jsonify({"encrypted_message": caesar(plain_text, key)})


@app.post("/api/caesar/decrypt")
def api_decrypt():
    data = request.get_json(silent=True) or {}
    cipher_text = str(data.get("cipher_text", ""))
    key = int(data.get("key", 0))
    return jsonify({"decrypted_message": caesar(cipher_text, -key)})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)