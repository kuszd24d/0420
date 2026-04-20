class Auto:
    def __init__(self, tipus, szin, ar):
        self.tipus = tipus
        self.szin = szin
        self.ar = int(ar)

    def __str__(self):
        return f"{self.tipus} típusú {self.szin} színű autó: {self.ar} Ft"


def main():
    autok = []

    # 3 autó adatai
    for i in range(3):
        tipus = input(f"Add meg az {i+1}. autó típusát: ")
        szin = input(f"Add meg az {i+1}. autó színét: ")
        ar = input(f"Add meg az {i+1}. autó árát (Ft): ")
        auto = Auto(tipus, szin, ar)
        autok.append(auto)

    # Legdrágább autó keresése és draga.txt-be írása
    legdraga = max(autok, key=lambda a: a.ar)
    with open("draga.txt", "w", encoding="utf-8") as f:
        f.write(f"{legdraga.tipus} típusú {legdraga.szin} színű autó a legdrágább: {legdraga.ar} Ft")

    print("A legdrágább autó adatai kiírva a draga.txt fájlba.")

    # Szín alapján keresés
    keresett_szin = input("\nAdd meg a keresett színt: ")
    talalatok = [a for a in autok if a.szin.lower() == keresett_szin.lower()]
    if talalatok:
        print(f"\n{keresett_szin} színű autók:")
        for auto in talalatok:
            print(auto)
    else:
        print(f"Nincs {keresett_szin} színű autó.")

    # Összérték
    osszertek = sum(a.ar for a in autok)
    print(f"\nA kereskedésben lévő autók összértéke: {osszertek} Ft")


if __name__ == "__main__":
    main()

