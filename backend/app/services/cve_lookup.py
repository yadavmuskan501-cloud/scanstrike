import requests
import os

NVD_API_BASE = "https://services.nvd.nist.gov/rest/json/cves/2.0"
NVD_API_KEY  = os.getenv("NVD_API_KEY", "")

KNOWN_CVES = {
    "http":  [{"cve_id": "CVE-2021-41773", "severity": "CRITICAL", "description": "Apache path traversal & RCE"}],
    "https": [{"cve_id": "CVE-2022-22720", "severity": "HIGH",     "description": "Apache HTTP request smuggling"}],
    "ftp":   [{"cve_id": "CVE-2019-12815", "severity": "HIGH",     "description": "ProFTPD arbitrary file copy via mod_copy"}],
    "ssh":   [{"cve_id": "CVE-2023-38408", "severity": "HIGH",     "description": "OpenSSH ssh-agent remote code execution"}],
    "smb":   [{"cve_id": "CVE-2017-0144",  "severity": "CRITICAL", "description": "EternalBlue SMB remote code execution"}],
    "mysql": [{"cve_id": "CVE-2021-2307",  "severity": "MEDIUM",   "description": "MySQL Server privilege escalation"}],
    "rdp":   [{"cve_id": "CVE-2019-0708",  "severity": "CRITICAL", "description": "BlueKeep RDP unauthenticated RCE"}],
    "smtp":  [{"cve_id": "CVE-2020-7247",  "severity": "HIGH",     "description": "OpenSMTPD remote code execution"}],
}

def lookup_cves(service_name: str) -> list:
    service_name = service_name.lower()

    if NVD_API_KEY:
        try:
            res = requests.get(
                NVD_API_BASE,
                params={"keywordSearch": service_name, "resultsPerPage": 5},
                headers={"apiKey": NVD_API_KEY},
                timeout=5
            )
            if res.status_code == 200:
                vulns = []
                for item in res.json().get("vulnerabilities", []):
                    cve    = item.get("cve", {})
                    cve_id = cve.get("id", "N/A")
                    desc   = cve.get("descriptions", [{}])[0].get("value", "")[:120]
                    metric = cve.get("metrics", {}).get("cvssMetricV31", [{}])[0]
                    sev    = metric.get("cvssData", {}).get("baseSeverity", "INFO") if metric else "INFO"
                    vulns.append({
                        "cve_id":      cve_id,
                        "severity":    sev,
                        "port":        "—",
                        "service":     service_name,
                        "description": desc
                    })
                return vulns
        except Exception:
            pass

    return [
        {**v, "port": "—", "service": service_name}
        for v in KNOWN_CVES.get(service_name, [])
    ]