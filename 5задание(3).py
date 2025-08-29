import random
import string
import json
from pathlib import Path

# ---------------- Задание 3 ----------------
def generate_password(length: int = 12) -> str:
    symbols = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choices(symbols, k=length))


def generate_user_json(filename: str = "user.json") -> None:
    user = {
        "name": random.choice(["John Doe", "Alice Smith", "Bob Johnson", "Eve Adams"]),
        "age": random.randint(18, 70),
        "email": random.choice(["john.doe", "alice.smith", "bob.johnson", "eve.adams"]) + "@example.com",
        "password": generate_password()
    }

    path = Path(filename)
    with path.open("w", encoding="utf-8") as f:
        json.dump(user, f, indent=4)

    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
        print(json.dumps(data, indent=4))


if __name__ == "__main__":
    generate_user_json()
