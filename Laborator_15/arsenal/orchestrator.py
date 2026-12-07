import argparse
import json
import os
from dataclasses import asdict

from arsenal.privesc.enum import enumereaza
from arsenal.aparare.parse_auth import citeste_esecuri, pe_ip
from arsenal.aparare.detector import suspecti
from arsenal.windows.inventar import Inventar
from arsenal.forensics.amprente import scaneaza


def ruleaza_misiune(d):
    raport = {}
    try:
        raport["privesc"] = enumereaza(d)
    except Exception as e:
        raport["privesc"] = f"eroare: {e}"

    try:
        raport["aparare"] = {
            "esecuri_pe_ip": pe_ip(citeste_esecuri(os.path.join(d, "auth.log"))),
            "suspecti": suspecti(pe_ip(citeste_esecuri(os.path.join(d, "auth.log")))),
        }
    except Exception as e:
        raport["aparare"] = f"eroare: {e}"

    try:
        inv = Inventar.din_json(d)
        raport["windows"] = {
            "procese_suspecte": [asdict(p) for p in inv.suspecte()],
            "alarme": inv.alarme(),
        }
    except Exception as e:
        raport["windows"] = f"eroare: {e}"

    try:
        raport["forensics"] = scaneaza(os.path.join(d, "probe"))
    except Exception as e:
        raport["forensics"] = f"eroare: {e}"

    return raport


def main():
    parser = argparse.ArgumentParser(description="Ruleaza arsenalul asupra unei misiuni.")
    parser.add_argument("tinta")
    args = parser.parse_args()

    if os.path.isdir(args.tinta):
        raport = ruleaza_misiune(args.tinta)
        with open("raport_misiune.json", "w", encoding="utf-8") as f:
            json.dump(raport, f, indent=2, ensure_ascii=False)
        print("Raport salvat in raport_misiune.json")
    else:
        print("Tinta nu este un director de misiune.")


if __name__ == "__main__":
    main()
