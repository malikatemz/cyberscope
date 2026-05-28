"""
ip_intel.py - IP threat intelligence via Shodan InternetDB, AbuseIPDB, VirusTotal.
Usage: python collectors/ip_intel.py --ip 1.2.3.4
"""
import argparse, os, requests
from datetime import datetime

def shodan_free(ip):
    r = requests.get(f"https://internetdb.shodan.io/{ip}", timeout=10)
    return r.json() if r.status_code == 200 else {"error": r.text}

def abuseipdb(ip):
    key = os.environ.get("ABUSEIPDB_API_KEY", "")
    if not key:
        return {"error": "ABUSEIPDB_API_KEY not set"}
    r = requests.get("https://api.abuseipdb.com/api/v2/check",
        headers={"Key": key, "Accept": "application/json"},
        params={"ipAddress": ip, "maxAgeInDays": 90}, timeout=10)
    return r.json().get("data", {})

def virustotal(ip):
    key = os.environ.get("VT_API_KEY", "")
    if not key:
        return {"error": "VT_API_KEY not set"}
    r = requests.get(f"https://www.virustotal.com/api/v3/ip_addresses/{ip}",
        headers={"x-apikey": key}, timeout=10)
    stats = r.json().get("data", {}).get("attributes", {}).get("last_analysis_stats", {})
    return {"malicious": stats.get("malicious", 0), "harmless": stats.get("harmless", 0)}

def report(ip):
    print(f"\n{'='*60}\n  IP Intelligence: {ip}\n  {datetime.now():%Y-%m-%d %H:%M:%S}\n{'='*60}\n")
    s = shodan_free(ip)
    print(f"[Shodan] Ports: {s.get('ports',[])}  Vulns: {s.get('vulns',[])}  Tags: {s.get('tags',[])}\n")
    a = abuseipdb(ip)
    if "error" not in a:
        print(f"[AbuseIPDB] Score: {a.get('abuseConfidenceScore')}%  Reports: {a.get('totalReports')}  Country: {a.get('countryCode')}\n")
    else:
        print(f"[AbuseIPDB] {a['error']}\n")
    v = virustotal(ip)
    if "error" not in v:
        print(f"[VirusTotal] Malicious: {v['malicious']}  Harmless: {v['harmless']}\n")
    else:
        print(f"[VirusTotal] {v['error']}\n")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--ip", required=True)
    args = p.parse_args()
    report(args.ip)
