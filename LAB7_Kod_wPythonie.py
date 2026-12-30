from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Adres:
    ulica: str
    nr_domu: str
    nr_mieszkania: str | None
    kod_pocztowy: str
    poczta: str

    def adres_na_koperte(self) -> str:
        if self.nr_mieszkania:
            numer = f"{self.nr_domu}/{self.nr_mieszkania}"
        else:
            numer = self.nr_domu
        return f"{self.ulica} {numer}\n{self.kod_pocztowy} {self.poczta}"

class Rodzina:
    LIMIT_OSOB = 4

    def __init__(self, nazwisko_rodowe: str, adres: Adres) -> None:
        self.nazwisko_rodowe = nazwisko_rodowe
        self.adres = adres
        self._ekipa: list[Osoba] = []

    @property
    def czlonkowie(self) -> tuple[Osoba, ...]:
        return tuple(self._ekipa)

    def _wepnij(self, ktos: Osoba) -> None:
        if ktos in self._ekipa:
            return
        if len(self._ekipa) >= self.LIMIT_OSOB:
            raise ValueError(f"Za dużo osób w rodzinie (max {self.LIMIT_OSOB})")
        self._ekipa.append(ktos)

    def _wypnij(self, ktos: Osoba) -> None:
        if ktos in self._ekipa:
            self._ekipa.remove(ktos)

class Osoba:
    def __init__(self, imie: str, nazwisko: str, wiek: int, ksywka: str = "") -> None:
        self._imie = imie
        self._nazwisko = nazwisko
        self.ksywka = ksywka
        self._wiek = wiek
        self._dom: Rodzina | None = None

    @property
    def imie(self) -> str:
        return self._imie

    @property
    def nazwisko(self) -> str:
        return self._nazwisko

    @property
    def fullname(self) -> str:
        return f"{self._imie} {self._nazwisko}"

    @property
    def wiek(self) -> int:
        return self._wiek

    def _postarzej(self, lata: int) -> int:
        if lata < 0:
            raise ValueError("Lata nie mogą być ujemne")
        self._wiek += lata
        return self._wiek

    @property
    def rodzina(self) -> Rodzina | None:
        return self._dom

    @rodzina.setter
    def rodzina(self, cel: Rodzina | None) -> None:
        if self._dom is cel:
            return

        if (
            cel is not None
            and len(cel.czlonkowie) >= Rodzina.LIMIT_OSOB
            and self not in cel.czlonkowie
        ):
            raise ValueError("Brak miejsca w tej rodzinie")

        poprzedni = self._dom
        self._dom = cel

        if poprzedni is not None:
            poprzedni._wypnij(self)
        if cel is not None:
            cel._wepnij(self)

class Rachunek:
    def __init__(self, data: datetime) -> None:
        self.data = data
        self._lista: list[PozycjaRachunku] = []

    def dodaj_pozycje(self, nazwa: str, cena: float) -> PozycjaRachunku:
        wpis = PozycjaRachunku(self, nazwa, cena)
        self._lista.append(wpis)
        return wpis

    @property
    def pozycje(self) -> tuple[PozycjaRachunku, ...]:
        return tuple(self._lista)

@dataclass(frozen=True)
class PozycjaRachunku:
    _parent: Rachunek = field(repr=False)
    nazwa: str
    cena: float

    @property
    def wlasciciel(self) -> Rachunek:
        return self._parent
