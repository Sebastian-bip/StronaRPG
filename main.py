# ===== FUNKCJE POMOCNICZE =====

def pobierz_nazwe():
    while True:
        nazwa = input("Podaj nazwę postaci: ").strip()

        if nazwa:
            return nazwa

        print("Nazwa nie może być pusta!")


def wybierz_klase():
    klasy = ["wojownik", "łotr", "mag"]

    while True:
        wybor = input("Wybierz klasę (wojownik / łotr / mag): ").lower().strip()

        if wybor in klasy:
            return wybor

        print("Niepoprawna klasa.")


def stworz_postac(nazwa, klasa):

    if klasa == "wojownik":
        hp = 60
        atk = 8

    elif klasa == "łotr":
        hp = 45
        atk = 9

    else:
        hp = 40
        atk = 10

    return {
        "nazwa": nazwa,
        "klasa": klasa,
        "hp": hp,
        "max_hp": hp,
        "atak": atk,
        "mikstury": 2,
        "zuzyte_mikstury": 0,
        "zloto": 20,
        "wygrane_walki": 0,
        "pokonane_elity": 0,
        "relikwie": []
    }


def pokaz_statystyki(gracz):
    print("\n===== POSTAĆ =====")
    print("Nazwa:", gracz["nazwa"])
    print("Klasa:", gracz["klasa"])
    print(f"HP: {gracz['hp']}/{gracz['max_hp']}")
    print("Atak:", gracz["atak"])
    print("Mikstury:", gracz["mikstury"])
    print("Złoto:", gracz["zloto"])
    print("Relikwie:", ", ".join(gracz["relikwie"]) if gracz["relikwie"] else "brak")
    print("==================\n")


# ===== RELIKWIE =====

def dodaj_relikwie(gracz, nazwa):

    if nazwa in gracz["relikwie"]:
        return

    gracz["relikwie"].append(nazwa)

    print(f"\nZdobyto relikwię: {nazwa}")

    if nazwa == "Krwawe Ostrze":
        gracz["atak"] += 3
        print("Atak wzrósł o 3!")

    elif nazwa == "Szmaragd Życia":
        gracz["max_hp"] += 10
        gracz["hp"] += 10
        print("Maksymalne życie wzrosło o 10!")

    elif nazwa == "Pierścień Alchemika":
        gracz["mikstury"] += 1
        print("Otrzymujesz dodatkową miksturę!")


# ===== PRZECIWNICY =====

def stworz_przeciwnika(numer_komnaty):

    if numer_komnaty == 1:
        return {
            "nazwa": "Goblin",
            "hp": 30,
            "atak": 6,
            "typ": "zwykły",
            "nagroda": 15
        }

    elif numer_komnaty == 4:
        return {
            "nazwa": "Strażnik Otchłani",
            "hp": 55,
            "atak": 10,
            "typ": "elita",
            "nagroda": 40
        }

    elif numer_komnaty == 5:
        return {
            "nazwa": "Władca Lochu",
            "hp": 80,
            "atak": 12,
            "typ": "boss",
            "nagroda": 100
        }


# ===== WALKA =====

def walka(gracz, przeciwnik):

    print(f"\nRozpoczyna się walka z: {przeciwnik['nazwa']}")

    tura = 1
    tarcza_maga = 5 if gracz["klasa"] == "mag" else 0

    while gracz["hp"] > 0 and przeciwnik["hp"] > 0:

        print("\n----------------")
        print(f"{gracz['nazwa']} HP: {gracz['hp']}/{gracz['max_hp']}")
        print(f"{przeciwnik['nazwa']} HP: {przeciwnik['hp']}")
        print("----------------")

        print("1 - Atak")
        print("2 - Mikstura")
        print("3 - Umiejętność specjalna")

        wybor = input("Akcja: ")

        if wybor == "1":

            dmg = gracz["atak"]
            przeciwnik["hp"] -= dmg
            print(f"Zadajesz {dmg} obrażeń.")

        elif wybor == "2":

            if gracz["mikstury"] <= 0:
                print("Brak mikstur!")
                continue

            if gracz["hp"] == gracz["max_hp"]:
                print("Masz pełne życie!")
                continue

            leczenie = 20

            gracz["hp"] += leczenie

            if gracz["hp"] > gracz["max_hp"]:
                gracz["hp"] = gracz["max_hp"]

            gracz["mikstury"] -= 1
            gracz["zuzyte_mikstury"] += 1

            print("Użyto mikstury.")

        elif wybor == "3":

            if gracz["klasa"] == "wojownik":

                dmg = gracz["atak"] + 5

            elif gracz["klasa"] == "łotr":

                if przeciwnik["hp"] <= 15:
                    dmg = gracz["atak"] + 8
                else:
                    dmg = gracz["atak"] + 3

            else:
                dmg = gracz["atak"] + 7

            przeciwnik["hp"] -= dmg

            print(f"Specjalny atak za {dmg} obrażeń!")

        else:
            print("Niepoprawny wybór.")
            continue

        if przeciwnik["hp"] <= 0:
            break

        dmg = przeciwnik["atak"]

        if gracz["klasa"] == "wojownik":
            dmg = max(1, dmg - 2)

        elif gracz["klasa"] == "łotr":

            if tura % 2 == 0:
                dmg = dmg // 2

        elif gracz["klasa"] == "mag":

            if tarcza_maga > 0:

                absorbcja = min(tarcza_maga, dmg)

                dmg -= absorbcja
                tarcza_maga -= absorbcja

        gracz["hp"] -= dmg

        print(f"Przeciwnik zadaje {dmg} obrażeń.")

        tura += 1

    if gracz["hp"] <= 0:
        print("\nZostałeś pokonany!")
        return False

    print(f"\nPokonano przeciwnika: {przeciwnik['nazwa']}")

    gracz["zloto"] += przeciwnik["nagroda"]
    gracz["wygrane_walki"] += 1

    print(f"Otrzymujesz {przeciwnik['nagroda']} złota.")

    if przeciwnik["typ"] == "elita":
        gracz["pokonane_elity"] += 1

    return True


# ===== KUPIEC =====

def kupiec(gracz):

    print("\nSpotykasz kupca.")

    while True:

        print("\n1 - Kup miksturę (15 złota)")
        print("2 - Zwiększ atak o 2 (25 złota)")
        print("3 - Opuść kupca")

        wybor = input("Wybór: ")

        if wybor == "1":

            if gracz["zloto"] >= 15:
                gracz["zloto"] -= 15
                gracz["mikstury"] += 1
                print("Kupiono miksturę.")
            else:
                print("Nie masz dość złota.")

        elif wybor == "2":

            if gracz["zloto"] >= 25:
                gracz["zloto"] -= 25
                gracz["atak"] += 2
                print("Atak zwiększony.")
            else:
                print("Nie masz dość złota.")

        elif wybor == "3":
            print("Odchodzisz od kupca.")
            break

        else:
            print("Niepoprawna opcja.")


# ===== KAPLICZKA =====

def kapliczka(gracz):

    print("\nOdnajdujesz starą kapliczkę.")

    print("1 - Złóż ofiarę z 10 HP i zdobądź relikwię")
    print("2 - Zignoruj")

    wybor = input("Wybór: ")

    if wybor == "1":

        if gracz["hp"] > 10:

            gracz["hp"] -= 10
            dodaj_relikwie(gracz, "Szmaragd Życia")

        else:
            print("Masz zbyt mało życia.")

    else:
        print("Odchodzisz.")


# ===== OCENA RUNU =====

def ocena_runu(gracz, boss_pokonany, miejsce_smierci):

    if (
        boss_pokonany
        and len(gracz["relikwie"]) >= 2
        and gracz["wygrane_walki"] >= 2
    ):
        return "LEGENDARNY RUN"

    if boss_pokonany:
        return "UDANY RUN"

    if miejsce_smierci in ["elita", "boss"]:
        return "BOHATERSKA PORAŻKA"

    return "NIEUDANA WYPRAWA"


# ===== GŁÓWNA GRA =====

def gra():

    print("=== LOCH ZAPOMNIANYCH KRÓLÓW ===")

    nazwa = pobierz_nazwe()
    klasa = wybierz_klase()

    gracz = stworz_postac(nazwa, klasa)

    boss_pokonany = False
    miejsce_smierci = ""

    pokaz_statystyki(gracz)

    # KOMNATA 1
    print("\nKOMNATA 1 - Zwykła walka")

    if not walka(gracz, stworz_przeciwnika(1)):
        miejsce_smierci = "zwykła"
        return zakoncz_gre(gracz, boss_pokonany, miejsce_smierci)

    dodaj_relikwie(gracz, "Krwawe Ostrze")

    # KOMNATA 2
    print("\nKOMNATA 2 - Kupiec")
    kupiec(gracz)

    # KOMNATA 3
    print("\nKOMNATA 3 - Kapliczka")
    kapliczka(gracz)

    # KOMNATA 4
    print("\nKOMNATA 4 - Elita")

    if not walka(gracz, stworz_przeciwnika(4)):
        miejsce_smierci = "elita"
        return zakoncz_gre(gracz, boss_pokonany, miejsce_smierci)

    dodaj_relikwie(gracz, "Pierścień Alchemika")

    # KOMNATA 5
    print("\nKOMNATA 5 - Boss")

    if not walka(gracz, stworz_przeciwnika(5)):
        miejsce_smierci = "boss"
        return zakoncz_gre(gracz, boss_pokonany, miejsce_smierci)

    boss_pokonany = True

    zakoncz_gre(gracz, boss_pokonany, miejsce_smierci)


# ===== PODSUMOWANIE =====

def zakoncz_gre(gracz, boss_pokonany, miejsce_smierci):

    print("\n==============================")
    print("PODSUMOWANIE KAMPANII")
    print("==============================")

    print("Postać:", gracz["nazwa"])
    print("Klasa:", gracz["klasa"])
    print(f"Życie: {gracz['hp']}/{gracz['max_hp']}")
    print("Wygrane walki:", gracz["wygrane_walki"])
    print("Pokonane elity:", gracz["pokonane_elity"])
    print("Zużyte mikstury:", gracz["zuzyte_mikstury"])
    print("Pozostałe mikstury:", gracz["mikstury"])
    print("Złoto:", gracz["zloto"])

    print(
        "Relikwie:",
        ", ".join(gracz["relikwie"]) if gracz["relikwie"] else "brak"
    )

    print("Boss pokonany:", "TAK" if boss_pokonany else "NIE")

    wynik = ocena_runu(
        gracz,
        boss_pokonany,
        miejsce_smierci
    )

    print("\nOcena runu:", wynik)


# ===== START =====

gra()