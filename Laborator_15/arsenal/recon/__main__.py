import argparse
import json
import socket


def recon(domeniu):
    rezultate = []
    for info in socket.getaddrinfo(domeniu, None):
        ip = info[4][0]
        if ip not in rezultate:
            rezultate.append(ip)
    return {"domeniu": domeniu, "adrese": rezultate}


def main():
    parser = argparse.ArgumentParser(description="Interogare DNS pentru o tinta permisa.")
    parser.add_argument("domeniu")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    rezultat = recon(args.domeniu)
    if args.json:
        print(json.dumps(rezultat, indent=2))
    else:
        print(f"Domeniu: {rezultat['domeniu']}")
        for ip in rezultat["adrese"]:
            print(f"  {ip}")


if __name__ == "__main__":
    main()
