# 🔭 CyberScope — OSINT Threat Intelligence Dashboard

Automated OSINT and threat intelligence gathering for IPs and domains.
Includes a Streamlit dashboard and CLI tools.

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
