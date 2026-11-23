# 🔭 CyberScope — OSINT Threat Intelligence Dashboard

Automated OSINT and threat intelligence gathering for IPs and domains.
Includes a Streamlit dashboard and CLI tools.

## Portfolio Status

**✅ Built** — this repository is the working implementation for the
[ThreatConnect AI](https://github.com/malikatemz/reimagined-octo-eureka/blob/main/ideas/it-security/threatconnect-ai.md)
opportunity in the [AI SaaS Portfolio](https://github.com/malikatemz/reimagined-octo-eureka).

**Verification (23 Nov 2026):** OSINT collectors, Streamlit dashboard, and CLI tools for IP, domain, DNS, and certificate intelligence; verified in the portfolio audit.

---

## Features
- **IP Intelligence:** Shodan (free), AbuseIPDB, VirusTotal
- **Domain Intelligence:** DNS records, certificate history (crt.sh)
- **Dashboard:** Streamlit UI for quick lookups
- **CLI tools:** Scriptable collectors for automation pipelines

## Setup
```bash
pip install -r requirements.txt

# Optional API keys for full functionality
export ABUSEIPDB_API_KEY=your_key
export VT_API_KEY=your_key
```

## Usage
```bash
# CLI
python collectors/ip_intel.py --ip 8.8.8.8
python collectors/domain_intel.py --domain google.com

# Dashboard
streamlit run dashboard/app.py
```

## Stack
Python 3.11+ · Streamlit · requests · Shodan InternetDB (free) · AbuseIPDB · VirusTotal

## Part of
[Cybersecurity + Automation + AI 5-Month Roadmap](https://github.com/malikatemz) — Month 2
