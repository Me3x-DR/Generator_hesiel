
import secrets

def generuj_manualne_heslo(dlzka=16):
    # Manuálne definované sady znakov
    male = "abcdefghijklmnopqrstuvwxyz"
    velke = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    cisla = "0123456789"
    specialne = "!@#$%^&*()-_=+[]{}<>?"

    # Spojenie do jedného balíka
    vsetky_znaky = male + velke + cisla + specialne

    # Bezpečné generovanie pomocou secrets
    heslo = "".join(secrets.choice(vsetky_znaky) for _ in range(dlzka))

    return heslo

# Vygenerovanie hesla
moje_heslo = generuj_manualne_heslo(20)
print(f"Manuálne vygenerované heslo je: {moje_heslo}")