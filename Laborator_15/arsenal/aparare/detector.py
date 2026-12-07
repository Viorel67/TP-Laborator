import argparse
from arsenal.aparare.parse_auth import citeste_esecuri, pe_ip


def suspecti(statistici, prag=10):
    return {ip: numar for ip, numar in statistici.items() if numar >= prag}


def main():
    parser = argparse.ArgumentParser(description="Detecteaza incercari repetate de autentificare.")
    parser.add_argument("fisier")
    parser.add_argument("--prag", type=int, default=10)
    args = parser.parse_args()

    statistici = pe_ip(citeste_esecuri(args.fisier))
    print(f"Esecuri de autentificare: {sum(statistici.values())}")
    for ip, nr in statistici.items():
        print(f"  {ip}: {nr}")
    print(f"Suspecti (prag {args.prag}):")
    for ip, nr in suspecti(statistici, args.prag).items():
        print(f"  {ip} ({nr} incercari) BRUTE FORCE")


if __name__ == "__main__":
    main()
