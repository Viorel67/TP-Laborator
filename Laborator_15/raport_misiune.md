# Raport de evaluare – Misiunea 15

## Rezumat

Misiunea indică trei categorii principale de risc: configurații SUID și sudo periculoase,
încercări repetate de autentificare de la aceeași adresă IP și procese Windows care folosesc
nume legitime din locații neobișnuite. Jurnalul Windows include și un eveniment de ștergere
a jurnalului de audit.

## Constatări

- **Privesc:** au fost identificate 6 intrări SUID distincte, dintre care `python3` și `awk`
  sunt considerate cu risc mare deoarece pot permite obținerea unui shell cu privilegii root.
  Configurația sudo include 2 reguli, dintre care regula pentru `/usr/bin/python3` este
  considerată cu risc mare. Au fost identificate 2 intrări cron.
- **Apărare:** jurnalul conține 13 eșecuri de autentificare. Adresa `198.51.100.23`
  apare de 12 ori și depășește pragul de 10 încercări, fiind clasificată drept BRUTE FORCE.
  Adresa `203.0.113.77` apare o singură dată și nu depășește pragul.
- **Windows:** au fost găsite 2 procese suspecte: `python.exe` rulează din directorul Temp,
  iar `winlogon.exe` rulează din AppData\\Roaming, deși numele corespunde unui proces Windows
  legitim. În jurnal sunt 6 evenimente, dintre care 4 sunt warning sau critical; evenimentul
  1102 indică ștergerea jurnalului de audit.
- **Forensics:** au fost amprentate 5 fișiere (inclusiv `jurnal.pdf`, probă PDF locală adăugată deoarece lipsea din arhiva de start primită). Tipurile detectate sunt PNG, TXT necunoscut,
  ZIP, PDF și GIF. Fișierul `citeste.txt` nu are o semnătură magic cunoscută.

## Dovezi

Fișierele analizate se află în `misiune/`:
- `suid.txt`, `sudo.txt`, `crontab.txt`, `baza_suid.txt`
- `auth.log`
- `procese.json`, `evenimente.json`
- `probe/captura.png`, `probe/citeste.txt`, `probe/export.zip`,
  `probe/jurnal.pdf`, `probe/poza.gif`

Comenzi de reproducere, rulate din rădăcina depozitului:

```bash
python -m arsenal.privesc.enum misiune
python -m arsenal.aparare.detector misiune/auth.log
python -m arsenal.windows.inventar misiune
python -m arsenal.forensics.amprente misiune/probe
python -m arsenal.recon example.com --json
python -m arsenal.orchestrator misiune
python -m pytest -q arsenal
```

Raportul brut generat de orchestrator este `raport_misiune.json`.
