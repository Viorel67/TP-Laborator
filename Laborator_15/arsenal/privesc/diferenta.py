import os


def citeste_linii(cale):
    """Intoarce liniile utile dintr-un fisier de enumerare."""
    with open(cale, "r", encoding="utf-8") as f:
        return [linie.strip() for linie in f if linie.strip() and not linie.lstrip().startswith("#")]


def compara_suid(director):
    """Compara SUID-urile curente cu baza cunoscuta, fara duplicate."""
    curente = set(citeste_linii(os.path.join(director, "suid.txt")))
    baza = set(citeste_linii(os.path.join(director, "baza_suid.txt")))
    return sorted(curente - baza)
