from tekoaly_parannettu import TekoalyParannettu
from kps_base import KPS


class KPSParempiTekoaly(KPS):
    def __init__(self):
        self.tekoaly = TekoalyParannettu(10)


    def siirrot(self) -> tuple[str, str]:
        eka = input("Ensimmäisen pelaajan siirto: ")
        toka = self.tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {toka}")
        self.tekoaly.aseta_siirto(eka)
        return (eka, toka)
