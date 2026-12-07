from sovelluslogiikka import Sovelluslogiikka
from collections.abc import Callable
from enum import Enum
from tkinter import ttk, constants, StringVar


def button_state(state: bool):
    return constants.NORMAL if state else constants.DISABLED


class Komento(Enum):
    SUMMA = 1
    EROTUS = 2
    NOLLAUS = 3
    KUMOA = 4


class KomentoLuokka:
    def __init__(self, logiikka: Sovelluslogiikka, vanhat: list[int], lue_syote: Callable[[], int]):
        self.lue = lue_syote
        self.logiikka = logiikka
        self.vanhat = vanhat

class Summa(KomentoLuokka):
    def suorita(self):
        self.vanhat.append(self.logiikka.arvo())
        self.logiikka.plus(self.lue())

class Erotus(KomentoLuokka):
    def suorita(self):
        self.vanhat.append(self.logiikka.arvo())
        self.logiikka.miinus(self.lue())

class Nollaus(KomentoLuokka):
    def suorita(self):
        self.vanhat.append(self.logiikka.arvo())
        self.logiikka.nollaa()

class Kumoa(KomentoLuokka):
    def suorita(self):
        if self.vanhat:
            self.logiikka.aseta_arvo(self.vanhat.pop())


class Kayttoliittyma:
    def __init__(self, logiikka: Sovelluslogiikka, root):
        self._sovelluslogiikka = logiikka
        self._root = root
        self._vanhat = []
        self._komennot = {
            Komento.SUMMA: Summa(logiikka, self._vanhat, self._lue_syote),
            Komento.EROTUS: Erotus(logiikka, self._vanhat, self._lue_syote),
            Komento.NOLLAUS: Nollaus(logiikka, self._vanhat, self._lue_syote),
            Komento.KUMOA: Kumoa(logiikka, self._vanhat, self._lue_syote),
        }

    def kaynnista(self):
        self._arvo_var = StringVar()
        self._arvo_var.set(self._sovelluslogiikka.arvo())
        self._syote_kentta = ttk.Entry(master=self._root)

        tulos_teksti = ttk.Label(textvariable=self._arvo_var)

        summa_painike = ttk.Button(
            master=self._root,
            text="Summa",
            command=lambda: self._suorita_komento(Komento.SUMMA)
        )

        erotus_painike = ttk.Button(
            master=self._root,
            text="Erotus",
            command=lambda: self._suorita_komento(Komento.EROTUS)
        )

        self._nollaus_painike = ttk.Button(
            master=self._root,
            text="Nollaus",
            state=constants.DISABLED,
            command=lambda: self._suorita_komento(Komento.NOLLAUS)
        )

        self._kumoa_painike = ttk.Button(
            master=self._root,
            text="Kumoa",
            state=constants.DISABLED,
            command=lambda: self._suorita_komento(Komento.KUMOA)
        )

        tulos_teksti.grid(columnspan=4)
        self._syote_kentta.grid(columnspan=4, sticky=(constants.E, constants.W))
        summa_painike.grid(row=2, column=0)
        erotus_painike.grid(row=2, column=1)
        self._nollaus_painike.grid(row=2, column=2)
        self._kumoa_painike.grid(row=2, column=3)

    def _lue_syote(self) -> int:
        try:
            return int(self._syote_kentta.get())
        except Exception:
            return 0

    def _suorita_komento(self, komento):
        self._komennot[komento].suorita()

        self._kumoa_painike["state"] = button_state(bool(self._vanhat))
        self._nollaus_painike["state"] = button_state(self._sovelluslogiikka.arvo() != 0)

        self._syote_kentta.delete(0, constants.END)
        self._arvo_var.set(self._sovelluslogiikka.arvo())
