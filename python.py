def creeaza_alfabet(alfabet, key2):
    nou_alfabet = ""
    for litera in key2 + alfabet:
        if litera not in nou_alfabet:
            nou_alfabet += litera
    return nou_alfabet


def cripteaza(text, alfabet, key):
    rezultat = ""
    for litera in text:
        pozitia = alfabet.index(litera)
        noua_pozitie = (pozitia + key) % len(alfabet)
        rezultat += alfabet[noua_pozitie]
    return rezultat


def descripteaza(text, alfabet, key):
    rezultat = ""
    for litera in text:
        pozitia = alfabet.index(litera)
        noua_pozitie = (pozitia - key) % len(alfabet)
        rezultat += alfabet[noua_pozitie]
    return rezultat

# Program principal
alfabet_initial = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
optiune = input("Alege (C)riptare sau (D)ecriptare: ").upper()

textul = input("Introdu mesajul: ").upper().replace(" ", "")  # majuscule + fara spatii

# Validare textului 
valid = True
for litera in textul:
    if litera not in alfabet_initial:
        valid = False
        break

if not valid:
    print("Mesajul trebuie sa contina doar litere A-Z")
    exit()

# Introducerea cheii numerice 
while True:
    key_input = input("Introdu cheia numerica (1-25): ")

    if key_input.isdigit():  # verifică dacă sunt doar cifre
        key = int(key_input)
        if 1 <= key <= 25:
            break
        else:
            print("Cheia trebuie să fie între 1 și 25")
    else:
        print("Introduceti doar cifre")

# Alegerea cheii alfabetice
folosim_key2 = input("Vrei să folosesti cheia alfabetica? (Y/N): ").upper()
key2 = ""

if folosim_key2 == "Y":
    while True:
        key2 = input("Introdu cheia alfabetica (minim 7 litere): ").upper()
        if len(key2) < 7:
            print("Cheia trebuie să contina minim 7 litere")
        else:
            break

# Construirea alfabetului final
if key2 != "":
    final_alfabet = creeaza_alfabet(alfabet_initial, key2)
else:
    final_alfabet = alfabet_initial

# Criptare sau decriptare
if optiune == "C":
    rezultat = cripteaza(textul, final_alfabet, key)
else:
    rezultat = descripteaza(textul, final_alfabet, key)

print("Rezultatul este:", rezultat)
