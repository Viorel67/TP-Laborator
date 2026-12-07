import os
from arsenal.privesc.enum import enumereaza
from arsenal.aparare.parse_auth import citeste_esecuri, pe_ip
from arsenal.aparare.detector import suspecti
from arsenal.windows.inventar import Inventar
from arsenal.forensics.amprente import tip, scaneaza

MISIUNE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "misiune")


def test_enumereaza_misiune():
    r = enumereaza(MISIUNE)
    assert r["suid"]["gasite"] == 6
    assert r["suid"]["risc_mare"] == 2
    assert r["sudo"]["gasite"] == 2
    assert r["cron"]["gasite"] == 2


def test_detector_auth():
    stats = pe_ip(citeste_esecuri(os.path.join(MISIUNE, "auth.log")))
    assert sum(stats.values()) == 13
    assert suspecti(stats) == {"198.51.100.23": 12}


def test_inventar_windows():
    inv = Inventar.din_json(MISIUNE)
    assert len(inv.suspecte()) == 2
    assert len(inv.alarme()) == 4


def test_forensics_magic_si_scanare():
    assert tip(b"GIF89a") == "GIF"
    assert len(scaneaza(os.path.join(MISIUNE, "probe"))) == 5
