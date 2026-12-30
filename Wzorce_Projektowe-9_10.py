import time
'''
# Zadanie 1 - Lab 9
class Magazyn:
    def __init__(self, pojemnosc: int):
        self.pojemnosc = pojemnosc
        self._stos: list[str] = []
        self._producenci: list["Producent"] = []
        self._konsumenci: list["Konsument"] = []

    def dodaj_producenta(self, producent: "Producent") -> None:
        if producent not in self._producenci:
            self._producenci.append(producent)

    def usun_producenta(self, producent: "Producent") -> None:
        if producent in self._producenci:
            self._producenci.remove(producent)

    def dodaj_konsumenta(self, konsument: "Konsument") -> None:
        if konsument not in self._konsumenci:
            self._konsumenci.append(konsument)

    def usun_konsumenta(self, konsument: "Konsument") -> None:
        if konsument in self._konsumenci:
            self._konsumenci.remove(konsument)

    def jestMiejsce(self) -> bool:
        return len(self._stos) < self.pojemnosc

    def saProdukty(self) -> bool:
        return len(self._stos) > 0

    def wstaw(self, produkt: str) -> None:
        if not self.jestMiejsce():
            raise OverflowError("Magazyn jest pełny.")
        self._stos.append(produkt)

    def pobierz(self) -> str:
        if not self.saProdukty():
            raise IndexError("Magazyn jest pusty.")
        return self._stos.pop()

    def powiadomProducentów(self) -> None:
        for producent in list(self._producenci):
            producent.produkuj(self)

    def powiadomKonsumentów(self) -> None:
        for konsument in list(self._konsumenci):
            konsument.konsumuj(self)

    def uruchom(self, max_iteracji: int | None = None, opoznienie: float = 2.0) -> None:
        iteracja = 0
        try:
            while max_iteracji is None or iteracja < max_iteracji:
                if self.jestMiejsce():
                    self.powiadomProducentów()
                if self.saProdukty():
                    self.powiadomKonsumentów()
                iteracja += 1
                time.sleep(opoznienie)
        except KeyboardInterrupt:
            print("\nZatrzymano pracę magazynu.")

class Producent:
    def __init__(self, nazwa: str):
        self.nazwa = nazwa
        self._licznik = 0

    def produkuj(self, magazyn: Magazyn) -> None:
        if magazyn.jestMiejsce():
            self._licznik += 1
            produkt = f"{self.nazwa}-{self._licznik}"
            magazyn.wstaw(produkt)
            print(f"[{self.nazwa}] wyprodukował i wstawił: {produkt}")

class Konsument:
    def __init__(self, nazwa: str):
        self.nazwa = nazwa

    def konsumuj(self, magazyn: Magazyn) -> None:
        if magazyn.saProdukty():
            produkt = magazyn.pobierz()
            print(f"[{self.nazwa}] skonsumował: {produkt}")

def testuj_kombinacje() -> None:
    for liczba_p in range(1, 4):
        for liczba_k in range(1, 4):
            print(f"\n  Test: {liczba_p} Producent(ów), {liczba_k} Konsument(ów) ")
            magazyn = Magazyn(pojemnosc=4)

            for i in range(1, liczba_p + 1):
                magazyn.dodaj_producenta(Producent(f"P{i}"))
            for j in range(1, liczba_k + 1):
                magazyn.dodaj_konsumenta(Konsument(f"K{j}"))

            magazyn.uruchom(max_iteracji=3, opoznienie=0.2)

if __name__ == "__main__":
    testuj_kombinacje()

 
# Zadanie 2 - Lab 10 
from abc import ABC, abstractmethod


class Component(ABC):
    @abstractmethod
    def send(self, message: str) -> None:
        pass


class User(Component):
    def __init__(self, name: str):
        self.name = name

    def send(self, message: str) -> None:
        print(f"[{self.name}] wiadomość: {message}")


class Group(Component):
    def __init__(self, name: str):
        self.name = name
        self._children: list[Component] = []

    def add(self, component: Component) -> None:
        if component not in self._children:
            self._children.append(component)

    def remove(self, component: Component) -> None:
        if component in self._children:
            self._children.remove(component)

    def send(self, message: str) -> None:
        for child in self._children:
            child.send(message)


def main() -> None:
    # Korzeń drzewa i 4 użytkownicy
    root = Group("Wszyscy")
    for u in (User("Gosia"), User("Bartek"), User("Nadia"), User("Nikodem")):
        root.add(u)

    # Test na płaskiej liście użytkowników
    print("Wysyłka do płaskiej listy")
    root.send("Test płaskiej listy")

    backend = Group("Backend")
    backend.add(User("Wiktoria"))
    backend.add(User("Sebastian"))

    devops = Group("DevOps")
    devops.add(User("Marta"))
    backend.add(devops)  

    frontend = Group("Frontend")
    frontend.add(User("Lilianna"))
    frontend.add(User("Igor"))
    frontend.add(User("Julia"))

    qa = Group("QA")
    qa.add(User("Karol"))

    root.add(backend)
    root.add(frontend)
    root.add(qa)

    # Test na strukturze drzewiastej
    print("\nWysyłka do hierarchii drzewiastej")
    root.send("Awaria środowiska testowego — prośba o weryfikację")


if __name__ == "__main__":
    main()
 '''

# Zadanie 3

import threading

class Singleton:
    _instance: "Singleton | None" = None
    _lock = threading.Lock()

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, value: str | None = None):
        if not hasattr(self, "_initialized"):
            self.value = value
            self._initialized = True

if __name__ == "__main__":
    s1 = Singleton("pierwsza wartość")
    s2 = Singleton("druga wartość")

    print("s1 is s2:", s1 is s2)
    print("s1.value:", s1.value)
    print("s2.value:", s2.value)

  