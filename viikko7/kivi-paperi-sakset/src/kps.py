from kps_base import KPS
from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from kps_parempi_tekoaly import KPSParempiTekoaly


def luo_peli(tyyppi: str) -> KPS | None:
    match tyyppi:
        case "a":
            return KPSPelaajaVsPelaaja()
        case "b":
            return KPSTekoaly()
        case "c":
            return KPSParempiTekoaly()
        case _:
            return None
