from kps_base import KPS


class KPSPelaajaVsPelaaja(KPS):
    def siirrot(self) -> tuple[str, str]:
        eka = input("Ensimmäisen pelaajan siirto: ")
        toka = input("Toisen pelaajan siirto: ")
        return (eka, toka)
