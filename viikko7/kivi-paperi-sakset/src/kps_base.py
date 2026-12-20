from tuomari import Tuomari
from abc import ABC, abstractmethod


def onko_ok_siirto(siirto: str) -> bool:
    return siirto == "k" or siirto == "p" or siirto == "s"


class KPS(ABC):
    @abstractmethod
    def siirrot(self) -> tuple[str, str]:
        pass


    def pelaa(self):
        tuomari = Tuomari()

        (ekan_siirto, tokan_siirto) = self.siirrot()

        while onko_ok_siirto(ekan_siirto) and onko_ok_siirto(tokan_siirto):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)
            (ekan_siirto, tokan_siirto) = self.siirrot()

        print("Kiitos!")
        print(tuomari)


