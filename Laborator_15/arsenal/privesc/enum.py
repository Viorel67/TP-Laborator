import argparse
import json
import os
from arsenal.privesc.diferenta import citeste_linii, compara_suid

RISC_SUID = {"/usr/bin/python3", "/usr/bin/awk"}
RISC_SUDO = {"/usr/bin/python3"}


def enumereaza(director):
    suid = sorted(set(citeste_linii(os.path.join(director, "suid.txt"))))
    sudo_linii = citeste_linii(os.path.join(director, "sudo.txt"))
    cron_linii = citeste_linii(os.path.join(director, "crontab.txt"))
    suid_risc = sorted(set(suid) & RISC_SUID)
    sudo_comenzi = [linie.split("NOPASSWD:")[-1].strip() if "NOPASSWD:" in linie
                    else linie.split("(ALL)")[-1].strip()
                    for linie in sudo_linii]
    sudo_risc = [cmd for cmd in sudo_comenzi if cmd in RISC_SUDO]
    utilizatori = sorted({linie.split()[0] for linie in sudo_linii if linie.split()})
    if any("root" in linie for linie in cron_linii):
        utilizatori.append("root")
    utilizatori = sorted(set(utilizatori))

    rezultat = {
        "suid": {"gasite": len(suid), "risc_mare": len(suid_risc), "risc": suid_risc},
        "sudo": {"gasite": len(sudo_linii), "risc_mare": len(sudo_risc), "risc": sudo_risc},
        "cron": {"gasite": len(cron_linii), "risc_mare": 0},
        "utilizatori_implicati": utilizatori,
        "suid_noi": compara_suid(director),
    }
    return rezultat


def main():
    parser = argparse.ArgumentParser(description="Enumera SUID, sudo si cron dintr-o misiune.")
    parser.add_argument("director")
    args = parser.parse_args()
    r = enumereaza(args.director)
    print(f"suid: {r['suid']['gasite']} gasite, {r['suid']['risc_mare']} cu risc mare")
    print(f"sudo: {r['sudo']['gasite']} gasite, {r['sudo']['risc_mare']} cu risc mare")
    print(f"cron: {r['cron']['gasite']} gasite, {r['cron']['risc_mare']} cu risc mare")
    print("utilizatori implicati: " + ", ".join(r["utilizatori_implicati"]))
    with open("enum.json", "w", encoding="utf-8") as f:
        json.dump(r, f, indent=2, ensure_ascii=False)
    print("Raport salvat in enum.json")


if __name__ == "__main__":
    main()
