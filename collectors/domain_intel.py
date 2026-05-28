"""
domain_intel.py - Domain OSINT: DNS records and certificate history.
Usage: python collectors/domain_intel.py --domain example.com
"""
import argparse, socket, requests

def dns_records(domain):
    try:
        return {"A": socket.gethostbyname(domain)}
    except Exception:
        return {"A": None}

def certs(domain):
    r = requests.get(f"https://crt.sh/?q={domain}&output=json", timeout=15)
    if r.status_code != 200:
        return []
    seen, unique = set(), []
    for e in r.json()[:20]:
        name = e.get("name_value","").strip()
        if name not in seen:
            seen.add(name)
            unique.append({"name": name, "issued": e.get("not_before","")[:10]})
    return unique

def report(domain):
    print(f"\n[*] Domain Intel: {domain}\n")
    print("[DNS]")
    for k,v in dns_records(domain).items():
        print(f"  {k}: {v}")
    print("\n[Certificate History]")
    for c in certs(domain)[:10]:
        print(f"  {c['issued']}  {c['name']}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--domain", required=True)
    args = p.parse_args()
    report(args.domain)
