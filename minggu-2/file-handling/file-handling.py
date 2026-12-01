def main() -> None:
    with open("./playground/read_this.txt", 'w+', encoding='utf-8') as f:
        f.write("Engkau bahkan bukan lagi variabel bagiku\nengkau adalah konstanta abadi yang tak tergantikan")
        f.seek(0)
        print(f.read())

if __name__ == '__main__':
    main()
