// ── Modal ─────────────────────────────────────────────────────────────────────
function openModal() {
  document.getElementById('modalOverlay').classList.add('open');
  document.getElementById('dateInput').value = new Date().toISOString().split('T')[0];
}

function closeModal(e) {
  if (!e || e.target === document.getElementById('modalOverlay')) {
    document.getElementById('modalOverlay').classList.remove('open');
  }
}

document.addEventListener('keydown', e => { if (e.key === 'Escape') closeModal(); });

// ── Type Toggle ───────────────────────────────────────────────────────────────
function setType(type) {
  document.getElementById('typeInput').value = type;
  document.getElementById('btnExpense').classList.toggle('active', type === 'expense');
  document.getElementById('btnIncome').classList.toggle('active', type === 'income');
  document.getElementById('expCats').style.display = type === 'expense' ? '' : 'none';
  document.getElementById('incCats').style.display = type === 'income' ? '' : 'none';

  // Select first option from the now-visible group
  const select = document.getElementById('categorySelect');
  const group = document.getElementById(type === 'expense' ? 'expCats' : 'incCats');
  if (group.options.length > 0) select.value = group.options[0].value;
}

// ── Charts ────────────────────────────────────────────────────────────────────
const GREEN = '#10b981';
const RED   = '#ef4444';
const BLUE  = '#3b82f6';
const PURPLE = '#8b5cf6';

const PIE_COLORS = [
  '#ef4444','#f97316','#eab308','#10b981',
  '#3b82f6','#8b5cf6','#ec4899','#6b7280','#14b8a6'
];

let lineChart, pieChart, barChart;

async function loadCharts() {
  const res  = await fetch(`/api/analytics?month=${SELECTED_MONTH}`);
  const data = await res.json();

  // Line chart – daily trend
  const lineCtx = document.getElementById('lineChart').getContext('2d');
  if (lineChart) lineChart.destroy();
  lineChart = new Chart(lineCtx, {
    type: 'line',
    data: {
      labels: data.line.labels,
      datasets: [
        {
          label: 'Income',
          data: data.line.income,
          borderColor: GREEN,
          backgroundColor: GREEN + '18',
          fill: true,
          tension: 0.4,
          pointRadius: 3,
          borderWidth: 2,
        },
        {
          label: 'Expense',
          data: data.line.expense,
          borderColor: RED,
          backgroundColor: RED + '18',
          fill: true,
          tension: 0.4,
          pointRadius: 3,
          borderWidth: 2,
        }
      ]
    },
    options: {
      responsive: true,
      plugins: { legend: { position: 'top', labels: { font: { size: 12 } } } },
      scales: {
        x: { grid: { display: false }, ticks: { font: { size: 11 } } },
        y: { grid: { color: '#f0f0f4' }, ticks: { font: { size: 11 }, callback: v => '₹' + v.toLocaleString() } }
      }
    }
  });

  // Pie chart – categories
  const pieCtx = document.getElementById('pieChart').getContext('2d');
  if (pieChart) pieChart.destroy();
  if (data.pie.labels.length === 0) {
    pieCtx.canvas.parentElement.querySelector('.chart-title').insertAdjacentHTML(
      'afterend', '<p style="text-align:center;color:#9ca3af;padding:2rem 0;font-size:13px">No expense data this month</p>'
    );
  } else {
    pieChart = new Chart(pieCtx, {
      type: 'doughnut',
      data: {
        labels: data.pie.labels,
        datasets: [{
          data: data.pie.data,
          backgroundColor: PIE_COLORS.slice(0, data.pie.labels.length),
          borderWidth: 2,
          borderColor: '#fff',
        }]
      },
      options: {
        responsive: true,
        plugins: {
          legend: { position: 'right', labels: { font: { size: 11 }, boxWidth: 12 } },
          tooltip: { callbacks: { label: ctx => ` ₹${ctx.parsed.toLocaleString()}` } }
        }
      }
    });
  }

  // Bar chart – 6 months
  const barCtx = document.getElementById('barChart').getContext('2d');
  if (barChart) barChart.destroy();
  barChart = new Chart(barCtx, {
    type: 'bar',
    data: {
      labels: data.bar.labels,
      datasets: [
        { label: 'Income', data: data.bar.income, backgroundColor: GREEN + 'cc', borderRadius: 6 },
        { label: 'Expense', data: data.bar.expense, backgroundColor: RED + 'cc', borderRadius: 6 }
      ]
    },
    options: {
      responsive: true,
      plugins: { legend: { position: 'top', labels: { font: { size: 12 } } } },
      scales: {
        x: { grid: { display: false }, ticks: { font: { size: 12 } } },
        y: { grid: { color: '#f0f0f4' }, ticks: { font: { size: 11 }, callback: v => '₹' + v.toLocaleString() } }
      }
    }
  });
}

document.addEventListener('DOMContentLoaded', loadCharts);
