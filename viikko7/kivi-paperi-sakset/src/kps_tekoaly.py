from tekoaly import Tekoaly
from kps_base import KPS


class KPSTekoaly(KPS):
    def __init__(self):
        self.tekoaly = Tekoaly()


    def siirrot(self) -> tuple[str, str]:
        eka = input("Ensimmäisen pelaajan siirto: ")
        toka = self.tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {toka}")
        return (eka, toka)
