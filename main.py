from operations import add, subtract, multiply, divide


def vraag_getal(tekst):
    while True:
        try:
            return float(input(tekst))
        except ValueError:
            print("ongeldige invoer. geef een getal")


def menu():
    print("Calculator")
    print("1. Optellen")
    print("2. aftrekken")
    print("3. vermenigvuldigen")
    print("4. delen")
    print("5. Stoppen")


def main():
    while True:
        menu()
        keuze = input("maak een keuze: ")

        if keuze == "5":
            print("Het programma stopt")
            break

        if keuze not in ["1", "2", "3", "4"]:
            print("Ongeldige keuze")
            continue

        a = vraag_getal("geef getal 1: ")
        b = vraag_getal("Geef getal 2: ")

        try:
            if keuze == "1":
                resultaat = add(a, b)
            elif keuze == "2":
                resultaat = subtract(a, b)
            elif keuze == "3":
                resultaat = multiply(a, b)
            elif keuze == "4":
                resultaat = divide(a, b)

            print(f"Resultaat: {resultaat}")

        except ValueError as fout:
            print(f"Fout: {fout}")


print("Calculator started")
main()
