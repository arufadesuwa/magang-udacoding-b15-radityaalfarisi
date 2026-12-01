import csv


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

    data = [["x", "y", "z"], [3.2, 4.2, 4.3], [5.5, 3.2, 4.4]]

    with open("./playground/write.csv", "w+", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(data)
        f.seek(0)
        header, reader = read_csv(f)
        print(header)
        for row in reader:
            print(row)

if __name__ == "__main__":
    main()
