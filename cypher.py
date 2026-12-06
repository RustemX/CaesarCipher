import string
from pathlib import Path

# кольцо: 161 символ
RING = (
    string.digits
    + "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    + "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
    + string.ascii_lowercase
    + string.ascii_uppercase
    + string.punctuation
    + " "
)


def encrypt(text, sid=70212446):
    """Шифрует text сдвигом sid % 11 вправо.
       Символы вне кольца возвращаются без изменений."""
    shift = sid % 11
    parts = []
    for ch in text:
        i = RING.find(ch)
        if i < 0:
            parts.append(ch)
        else:
            j = (i + shift) % len(RING)
            parts.append(RING[j])
    result = "".join(parts)
    return result


def decrypt(text, sid=70212446):
    """Расшифровывает text сдвигом sid % 11 влево.
       Cимволы вне кольца возвращаются без изменений."""
    shift = sid % 11
    parts = []
    for ch in text:
        i = RING.find(ch)
        if i < 0:
            parts.append(ch)
        else:
            j = (i - shift) % len(RING)
            parts.append(RING[j])
    result = "".join(parts)
    return result


if __name__ == "__main__":
    base = Path(__file__).parent

    with open(base / "encrypt.txt", encoding="utf-8") as src, \
         open(base / "encrypt_result.txt", "w", encoding="utf-8") as dst:
        for line in src:
            clean_line = line.rstrip("\n")
            result = encrypt(clean_line)
            dst.write(result + "\n")
            print(result)

    with open(base / "decrypt.txt", encoding="utf-8") as src, \
         open(base / "decrypt_result.txt", "w", encoding="utf-8") as dst:
        for line in src:
            clean_line = line.rstrip("\n")
            result = decrypt(clean_line)
            dst.write(result + "\n")
            print(result)
