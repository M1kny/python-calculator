def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Chyba: Nelze dělit nulou!"
    return x / y

def main():
    print("Jednoduchá kalkulačka v Python-e")
    print("Vyberte operáciu:")
    print("1. Sčítanie")
    print("2. Odčítanie")
    print("3. Násobenie")
    print("4. Delenie")
    
    while True:
        try:
            # Užívateľská voľba operácie
            choice = input("Zadajte voľbu (1/2/3/4) alebo 'q' na ukončenie: ")
            
            if choice == 'q':
                print("Ďakujeme za použitie kalkulačky. Majte pekný deň!")
                break

            if choice not in ['1', '2', '3', '4']:
                print("Neplatná voľba, skúste to znova.")
                continue

            # Užívateľ zadá dve čísla
            num1 = float(input("Zadajte prvé číslo: "))
            num2 = float(input("Zadajte druhé číslo: "))

            # Vykonanie operácie podľa výberu
            if choice == '1':
                print(f"Výsledok: {num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"Výsledok: {num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"Výsledok: {num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                print(f"Výsledok: {num1} / {num2} = {divide(num1, num2)}")
        
        except ValueError:
            print("Chyba: Neplatný vstup, prosím zadajte číslo.")

if __name__ == "__main__":
    main()
