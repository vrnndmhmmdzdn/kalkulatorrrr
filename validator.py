def validasi_input(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value == "":
            print("Input tidak boleh kosong!")
        else:
            return value

def validasi_angka(prompt: str) -> float:
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Angka tidak boleh negatif!")
            else:
                return value
        except ValueError:
            print("Masukkan angka yang valid!")

def validasi_integer(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Angka harus lebih dari 0!")
            else:
                return value
        except ValueError:
            print("Masukkan bilangan bulat yang valid!")