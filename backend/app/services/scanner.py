import nmap
import threading
from ..models.scan_result import ScanResult

SCAN_PROFILES = {
    "quick":   "-T4 -F",
    "full":    "-T4 -p-",
    "vuln":    "-T4 --script vuln",
    "stealth": "-sS -T2 -F"
}

def run_scan_async(scan_id: str, target: str, scan_type: str):
    thread = threading.Thread(
        target=_execute_scan,
        args=(scan_id, target, scan_type),
        daemon=True
    )
    thread.start()

def _execute_scan(scan_id: str, target: str, scan_type: str):
    result = ScanResult.get(scan_id)
    if not result:
        return

    result.status  = "running"
    result.message = "Scanning in progress..."
    result.update()                          # ← add this

    try:
        nm   = nmap.PortScanner()
        args = SCAN_PROFILES.get(scan_type, SCAN_PROFILES["quick"])
        nm.scan(hosts=target, arguments=args)

        for host in nm.all_hosts():
            for proto in nm[host].all_protocols():
                for port in nm[host][proto].keys():
                    svc = nm[host][proto][port]
                    if svc['state'] == 'open':
                        result.open_ports.append({
                            "port":     port,
                            "protocol": proto,
                            "service":  svc.get('name', 'unknown'),
                            "version":  svc.get('version', '')
                        })

        from .cve_lookup import lookup_cves
        for port_info in result.open_ports:
            vulns = lookup_cves(port_info["service"])
            for v in vulns:
                v["port"] = port_info["port"]
            result.vulnerabilities.extend(vulns)

        for v in result.vulnerabilities:
            sev = v.get("severity", "").upper()
            if   sev == "CRITICAL": result.critical_count += 1
            elif sev == "HIGH":     result.high_count     += 1
            elif sev == "MEDIUM":   result.medium_count   += 1
            elif sev == "LOW":      result.low_count      += 1
            else:                   result.info_count     += 1

        if   result.critical_count: result.highest_severity = "CRITICAL"
        elif result.high_count:     result.highest_severity = "HIGH"
        elif result.medium_count:   result.highest_severity = "MEDIUM"
        elif result.low_count:      result.highest_severity = "LOW"
        else:                       result.highest_severity = "INFO"

        result.status  = "done"
        result.message = (
            f"Found {len(result.open_ports)} open ports, "
            f"{len(result.vulnerabilities)} vulnerabilities"
        )
        result.update()                      # ← add this

    except Exception as e:
        result.status  = "error"
        result.message = str(e)
        result.update()                      # ← add this