// scanner.js — Handles scan trigger and status polling

let currentScanId = null;
let pollInterval = null;

async function launchScan() {
  const target = document.getElementById('targetInput').value.trim();
  const scanType = document.getElementById('scanType').value;

  if (!target) {
    alert('Please enter a target IP or hostname.');
    return;
  }

  const btn = document.getElementById('launchBtn');
  btn.disabled = true;
  btn.textContent = '⏳ SCANNING...';

  showStatus('Connecting to scanner...');

  try {
    const res = await fetch('/api/scan/start', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ target, scan_type: scanType })
    });
    const data = await res.json();
    currentScanId = data.scan_id;
    showStatus(`Scan started [ID: ${currentScanId}]`);
    startPolling();
  } catch (err) {
    showStatus('⚠ Backend not connected yet.');
    btn.disabled = false;
    btn.innerHTML = '<span class="btn-icon">▶</span> LAUNCH SCAN';
  }
}

function startPolling() {
  let progress = 10;
  pollInterval = setInterval(async () => {
    try {
      const res = await fetch(`/api/scan/status/${currentScanId}`);
      const data = await res.json();
      progress = Math.min(progress + 15, 90);
      setLoader(progress);
      showStatus(`Status: ${data.status} — ${data.message || ''}`);
      if (data.status === 'done' || data.status === 'complete') {
        setLoader(100);
        showStatus('✅ Scan complete! Redirecting to dashboard...');
        clearInterval(pollInterval);
        setTimeout(() => { window.location.href = '/dashboard'; }, 1500);
      }
    } catch {
      clearInterval(pollInterval);
    }
  }, 2000);
}

function showStatus(msg) {
  const el = document.getElementById('scanStatus');
  el.classList.remove('hidden');
  document.getElementById('statusText').textContent = msg;
}

function setLoader(pct) {
  document.getElementById('loaderFill').style.width = pct + '%';
}

// Load stats on page load
async function loadStats() {
  try {
    const res = await fetch('/api/history');
    const data = await res.json();
    document.getElementById('totalScans').textContent = data.total || 0;
    document.getElementById('criticalCount').textContent = data.total_critical || 0;
    document.getElementById('hostsScanned').textContent = data.unique_hosts || 0;
  } catch { /* backend not ready */ }
}

document.addEventListener('DOMContentLoaded', loadStats);