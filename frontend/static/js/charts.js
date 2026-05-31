// charts.js — Severity Chart using Chart.js

function renderSeverityChart(data) {
  const ctx = document.getElementById('severityChart');
  if (!ctx) return;

  new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels: ['Critical', 'High', 'Medium', 'Low', 'Info'],
      datasets: [{
        data: [
          data.critical || 0,
          data.high || 0,
          data.medium || 0,
          data.low || 0,
          data.info || 0
        ],
        backgroundColor: [
          'rgba(255,51,85,0.85)',
          'rgba(255,140,0,0.85)',
          'rgba(255,215,0,0.85)',
          'rgba(0,255,136,0.75)',
          'rgba(0,200,255,0.6)'
        ],
        borderColor: '#0f1522',
        borderWidth: 2
      }]
    },
    options: {
      responsive: true,
      plugins: {
        legend: {
          position: 'right',
          labels: {
            color: '#c8d8e8',
            font: { family: "'Share Tech Mono', monospace", size: 11 },
            padding: 14
          }
        }
      },
      cutout: '65%'
    }
  });
}