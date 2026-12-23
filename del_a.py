import random


def spela_gissa_talet() -> None:
    hemligt_tal = random.randint(1, 200)
    max_forsok = 10
    gissningar: list[int] = []

    print("Jag har valt ett tal mellan 1 och 200.")
    print(f"Du har {max_forsok} försök.\n")

    while len(gissningar) < max_forsok:
        forsok_nr = len(gissningar) + 1
        inmatning = input(f"Försök {forsok_nr}: ").strip()

        if not inmatning:
            print("Fel: du måste ange ett heltal.\n")
            continue

        try:
            gissning = int(inmatning)
        except ValueError:
            print("Fel: du måste ange ett heltal.\n")
            continue

        gissningar.append(gissning)

        if gissning == hemligt_tal:
            print(f"Rätt! Du klarade det på {forsok_nr} försök.\n")
            break
        elif gissning < hemligt_tal:
            print("För lågt.\n")
        else:
            print("För högt.\n")
    else:
        print(f"Slut på försök! Talet var {hemligt_tal}.\n")

    gissningar_text = ", ".join(str(g) for g in gissningar)
    print(f"Antal försök: {len(gissningar)}")
    print(f"Dina gissningar: {gissningar_text}")
    if gissningar:
        print(f"Bästa gissning (närmast): {min(gissningar, key=lambda g: abs(g - hemligt_tal))}")
        print(f"Sämsta gissning (längst ifrån): {max(gissningar, key=lambda g: abs(g - hemligt_tal))}")


if __name__ == "__main__":
    spela_gissa_talet()
