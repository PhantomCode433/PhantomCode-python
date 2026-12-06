while True:
  text = input(">>>")
import base64


def encode(text: str, encoding: str = "utf-8") -> str:
    return base64.b64encode(text.encode(encoding)).decode("ascii")


def decode(b64: str, encoding: str = "utf-8") -> str:
    return base64.b64decode(b64.encode("ascii")).decode(encoding)


def main():
    while True:
        action = input("e - кодировать, d - декодировать, q - выход: ").strip().lower()
        if action == "q":
            break
        if action not in ("e", "d"):
            print("Введите e, d или q")
            continue
        text = input("Текст: ")
        try:
            print("Результат:", encode(text) if action == "e" else decode(text))
        except Exception as e:
            print("Ошибка:", e)


if __name__ == "__main__":
    main()
