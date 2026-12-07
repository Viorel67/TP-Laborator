import re


def citeste_esecuri(cale):
    """Extrage IP-urile din liniile Failed password ale auth.log."""
    esecuri = []
    pattern = re.compile(r"Failed password .* from ([0-9.]+)")
    with open(cale, "r", encoding="utf-8", errors="replace") as f:
        for linie in f:
            match = pattern.search(linie)
            if match:
                esecuri.append(match.group(1))
    return esecuri


def pe_ip(esecuri):
    """Numara incercarile esuate pentru fiecare IP."""
    rezultat = {}
    for ip in esecuri:
        rezultat[ip] = rezultat.get(ip, 0) + 1
    return dict(sorted(rezultat.items()))
