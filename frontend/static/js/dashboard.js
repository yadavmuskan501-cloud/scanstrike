// dashboard.js — Load and render scan results on dashboard

async function refreshDashboard() {
  document.getElementById('lastUpdated').textContent =
    'Last updated: ' + new Date().toLocaleTimeString();
  await loadLatestResults();
  await loadHistory();
}

async function loadLatestResults() {
  try {
    const res = await fetch('/api/history');
    const data = await res.json();
    if (!data.scans || data.scans.length === 0) return;

    const latest = data.scans[0];

    // Render chart
    renderSeverityChart({
      critical: latest.critical_count,
      high: latest.high_count,
      medium: latest.medium_count,
      low: latest.low_count,
      info: latest.info_count
    });

    // Render ports
    const portsList = document.getElementById('portsList');
    if (latest.open_ports && latest.open_ports.length > 0) {
      portsList.innerHTML = latest.open_ports.map(p =>
        `<span class="port-badge open">${p.port}/${p.protocol} <small>${p.service}</small></span>`
      ).join('');
    }

    // Render vuln table
    const tbody = document.getElementById('vulnTableBody');
    if (latest.vulnerabilities && latest.vulnerabilities.length > 0) {
      tbody.innerHTML = latest.vulnerabilities.map(v => `
        <tr>
          <td>${v.cve_id || '—'}</td>
          <td><span class="badge ${v.severity.toLowerCase()}">${v.severity}</span></td>
          <td>${v.port}</td>
          <td>${v.service}</td>
          <td>${v.description}</td>
        </tr>
      `).join('');
    }
  } catch {
    // Backend not connected yet — show placeholder
  }
}

async function loadHistory() {
  try {
    const res = await fetch('/api/history');
    const data = await res.json();
    const list = document.getElementById('historyList');

    if (!data.scans || data.scans.length === 0) {
      list.innerHTML = '<p class="placeholder-text">No scans yet.</p>';
      return;
    }

    list.innerHTML = data.scans.map(scan => `
      <div class="history-item" onclick="window.location='/api/report/${scan.id}'">
        <span>${scan.target}</span>
        <span class="badge ${scan.highest_severity?.toLowerCase() || 'low'}">${scan.highest_severity || 'LOW'}</span>
        <span style="color:var(--text-dim)">${scan.scan_type}</span>
        <span style="color:var(--text-dim)">${scan.timestamp}</span>
      </div>
    `).join('');
  } catch { /* backend not ready */ }
}

document.addEventListener('DOMContentLoaded', refreshDashboard);