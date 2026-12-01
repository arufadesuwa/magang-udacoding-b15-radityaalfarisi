import csv
import json

data = [["x", "y", "z"], [3.2, 4.2, 4.3], [5.5, 3.2, 4.4]]

person = {
    "name": "Arufa",
    "isLarp": True,
    "favoriteNumber": 67,
    "log": [
        {"date": "2067-05-33", "location": "Palo Alto"},
        {"data": "2033-05-21", "location": "Sillicon Valley"}
    ]
}

def read_csv(file):
    reader = csv.reader(file)
    header = next(reader)
    return header, reader


def main() -> None:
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
    with open('./playground/write.csv', 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f, delimiter=',')
        for row in reader:
            print(row)

    with open('./playground/me.json', 'w', encoding='utf-8') as f:
        json.dump(person, f, indent=4)

    with open('./playground/me.json', 'r', encoding='utf-8') as f:
        res = json.load(f)
        print(res)

if __name__ == "__main__":
    main()
