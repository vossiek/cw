"""Encrypt video/poster/meta for the password-protected cw page.

Usage: python3 encrypt.py PASSWORD SRC_DIR OUT_DIR
Format of each .enc file: 12-byte IV || AES-256-GCM ciphertext+tag.
Key: PBKDF2-HMAC-SHA256(password, salt, ITER) -> 32 bytes. Salt+iter in params.json.
"""
import json, os, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

ITER = 1_500_000
pw, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
salt = os.urandom(16)
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(pw.encode())
aes = AESGCM(key)

def enc(data: bytes, name: str):
    iv = os.urandom(12)
    with open(os.path.join(out, name), "wb") as f:
        f.write(iv + aes.encrypt(iv, data, None))

meta = {
    "title": "Klinische Vermählung",
    "sub": "Petra & Henry · 3. August 2026",
    "doctitle": "Klinische Vermählung – Petra & Henry",
}
enc(json.dumps(meta, ensure_ascii=False).encode(), "meta.enc")
enc(open(os.path.join(src, "poster.jpg"), "rb").read(), "poster.enc")
enc(open(os.path.join(src, "video.mp4"), "rb").read(), "video.enc")
json.dump({"salt": salt.hex(), "iter": ITER}, open(os.path.join(out, "params.json"), "w"))
print("ok")
