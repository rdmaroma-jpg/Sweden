import random


def slumpa_lottotal(antal: int = 7, min_tal: int = 1, max_tal: int = 50) -> list[int]:
    lottotal: list[int] = []
    while len(lottotal) < antal:
        tal = random.randint(min_tal, max_tal)
        if tal not in lottotal:
            lottotal.append(tal)
    return lottotal


def las_in_anvandartal(antal: int = 7, min_tal: int = 1, max_tal: int = 50) -> list[int]:
    anvandartal: list[int] = []
    print(f"Ange {antal} tal mellan {min_tal} och {max_tal}:")

    while len(anvandartal) < antal:
        nr = len(anvandartal) + 1
        inmatning = input(f"Tal {nr}: ").strip()

        try:
            tal = int(inmatning)
        except ValueError:
            print(f"Fel: du måste ange ett heltal mellan {min_tal} och {max_tal}.")
            continue

        if tal < min_tal or tal > max_tal:
            print(f"Fel: talet måste vara mellan {min_tal} och {max_tal}.")
            continue

        if tal in anvandartal:
            print("Fel: talet har redan angetts.")
            continue

        anvandartal.append(tal)
        print("Talet godkänt.")

    return anvandartal


def jamfor_listor(anvandartal: list[int], lottotal: list[int]) -> list[int]:
    ratta_tal: list[int] = []
    for tal in anvandartal:
        for lotto in lottotal:
            if tal == lotto and tal not in ratta_tal:
                ratta_tal.append(tal)
    return ratta_tal


def main() -> None:
    lottotal = slumpa_lottotal(7, 1, 50)
    anvandartal = las_in_anvandartal(7, 1, 50)

    anvandartal.sort()
    lottotal.sort()
    ratta_tal = jamfor_listor(anvandartal, lottotal)

    print(f"\nDina tal: {', '.join(str(t) for t in anvandartal)}")
    print(f"Lottotal: {', '.join(str(t) for t in lottotal)}")
    print(f"\nAntal rätt: {len(ratta_tal)}")
    if ratta_tal:
        print(f"Rätt gissade tal: {', '.join(str(t) for t in ratta_tal)}")
    else:
        print("Rätt gissade tal: inga")


if __name__ == "__main__":
    main()
