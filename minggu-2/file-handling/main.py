import csv
import json
from pathlib import Path

from core import NumberCantBeNegativeException, check_age, data, person, read_csv

playground = Path("./playground")


def main() -> None:
    playground.mkdir(exist_ok=True)

    for item in playground.iterdir():
        type = "DIR " if item.is_dir() else "File "
        print(f"{type}: {item.name}")

    with open("./playground/read_this.txt", "w+", encoding="utf-8") as f:
        f.write(
            "Engkau bahkan bukan lagi variabel bagiku\nengkau adalah konstanta abadi yang tak tergantikan"
        )
        f.seek(0)
        print(f.read())

    with open("./playground/data.csv", "r", newline="", encoding="utf-8") as f:
        header, reader = read_csv(f)

        print(header)
        for row in reader:
            print(row)

    with open("./playground/write.csv", "w+", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(data)
        f.seek(0)
        header, reader = read_csv(f)
        print(header)
        for row in reader:
            print(row)

    # using dictWriter
    with open("./playground/write.csv", "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=",")
        for row in reader:
            print(row)

    with open("./playground/me.json", "w", encoding="utf-8") as f:
        json.dump(person, f, indent=4)

    with open("./playground/me.json", "r", encoding="utf-8") as f:
        res = json.load(f)
        print(res)

def demo_errors() -> None:
    # try/except/else/finally + raise + custom exception
    for age in (20, 10, -2, "x"):
        try:
            result = check_age(age)
        except NumberCantBeNegativeException as e:
            print(f"Custom error: {e}")
        except TypeError as e:
            print(f"Type error: {e}")
        else:
            print(f"{age} -> {result}")
        finally:
            print("-- selesai --")

    try:
        with open(playground / "tidak_ada.txt", encoding="utf-8") as f:
            f.read()
    except FileNotFoundError:
        print("File tidak ditemukan")


if __name__ == "__main__":
    main()
    demo_errors()
