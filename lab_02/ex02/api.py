from flask import Flask, request, jsonify
from cipher.playfair import PlayFairCipher

app = Flask(__name__)
playfair_cipher = PlayFairCipher()


@app.route("/api/playfair/creatematrix", methods=["POST"])
def playfair_create_matrix():
    data = request.json
    key = data["key"]
    matrix = playfair_cipher.create_playfair_matrix(key)
    return jsonify({"playfair_matrix": matrix})


@app.route("/api/playfair/encrypt", methods=["POST"])
def playfair_encrypt():
    data = request.json
    plain_text = data["plain_text"]
    key = data["key"]
    encrypted_text = playfair_cipher.encrypt_text(plain_text, key)
    return jsonify({"encrypted_message": encrypted_text})


@app.route("/api/playfair/decrypt", methods=["POST"])
def playfair_decrypt():
    data = request.json
    cipher_text = data["cipher_text"]
    key = data["key"]
    decrypted_text = playfair_cipher.decrypt_text(cipher_text, key)
    return jsonify({"decrypted_message": decrypted_text})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)