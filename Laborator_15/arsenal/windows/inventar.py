import argparse
import json
import os
from dataclasses import dataclass


@dataclass
class Proces:
    pid: int
    nume: str
    user: str
    cale: str


class Inventar:
    def __init__(self, procese, evenimente):
        self.procese = procese
        self.evenimente = evenimente

    @classmethod
    def din_json(cls, director):
        with open(os.path.join(director, "procese.json"), "r", encoding="utf-8") as f:
            procese_raw = json.load(f)
        with open(os.path.join(director, "evenimente.json"), "r", encoding="utf-8") as f:
            evenimente = json.load(f)
        procese = [Proces(**p) for p in procese_raw]
        return cls(procese, evenimente)

    def suspecte(self):
        suspecte = []
        for p in self.procese:
            cale = p.cale.lower()
            if p.nume.lower() == "python.exe" and "temp" in cale:
                suspecte.append(p)
            elif p.nume.lower() == "winlogon.exe" and "roaming" in cale:
                suspecte.append(p)
        return suspecte

    def alarme(self):
        return [e for e in self.evenimente if e.get("nivel") in ("warning", "critical")]


def main():
    parser = argparse.ArgumentParser(description="Inventar procese si evenimente Windows.")
    parser.add_argument("director")
    args = parser.parse_args()
    inv = Inventar.din_json(args.director)
    suspecte = inv.suspecte()
    alarme = inv.alarme()
    print(f"Procese: {len(inv.procese)} | suspecte: {len(suspecte)}")
    for p in suspecte:
        print(f"  [{p.pid}] {p.nume} ({p.user}) {p.cale}")
    print(f"Evenimente: {len(inv.evenimente)} | alarma: {len(alarme)}")
    for e in alarme:
        print(f"  {e['id']} [{e['nivel']}] {e['cont']}: {e['mesaj']}")


if __name__ == "__main__":
    main()
