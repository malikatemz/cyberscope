"""
CyberScope Dashboard - Streamlit UI for threat intelligence.
Run: streamlit run dashboard/app.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import streamlit as st
from collectors.ip_intel import shodan_free, abuseipdb, virustotal
from collectors.domain_intel import dns_records, certs

st.set_page_config(page_title="CyberScope", page_icon="🔭", layout="wide")
st.title("🔭 CyberScope — OSINT Threat Intelligence")

tab1, tab2 = st.tabs(["IP Intelligence", "Domain Intelligence"])

with tab1:
    ip = st.text_input("Enter IP address", placeholder="1.2.3.4")
    if st.button("Investigate IP") and ip:
        with st.spinner("Gathering intelligence..."):
            c1, c2, c3 = st.columns(3)
            with c1:
                st.subheader("Shodan")
                st.json(shodan_free(ip))
            with c2:
                st.subheader("AbuseIPDB")
                a = abuseipdb(ip)
                if "error" not in a:
                    st.metric("Abuse Score", f"{a.get('abuseConfidenceScore',0)}%")
                    st.write(f"Reports: {a.get('totalReports',0)}")
                else:
                    st.warning(a["error"])
            with c3:
                st.subheader("VirusTotal")
                v = virustotal(ip)
                if "error" not in v:
                    st.metric("Malicious", v["malicious"])
                else:
                    st.warning(v["error"])

with tab2:
    domain = st.text_input("Enter domain", placeholder="example.com")
    if st.button("Investigate Domain") and domain:
        with st.spinner("Gathering intelligence..."):
            c1, c2 = st.columns(2)
            with c1:
                st.subheader("DNS")
                st.json(dns_records(domain))
            with c2:
                st.subheader("Certificate History")
                for c in certs(domain)[:15]:
                    st.text(f"{c['issued']}  {c['name']}")
