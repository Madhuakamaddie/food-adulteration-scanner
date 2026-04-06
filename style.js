let chart;
let history = [];

function createChart(data) {
  const ctx = document.getElementById('chart').getContext('2d');

  if (chart) chart.destroy();

  chart = new Chart(ctx, {
    type: 'line',
    data: {
      labels: ["UV", "Blue", "Green", "Red", "IR"],
      datasets: [{
        label: "Spectral Data",
        data: data,
        borderColor: "cyan",
        fill: false
      }]
    }
  });
}

function scanSample() {
  const food = document.getElementById("foodType").value;

  // Simulated data
  const spectralData = Array.from({length: 5}, () => Math.random() * 300);

  createChart(spectralData);

  const isAdulterated = Math.random() > 0.5;
  const confidence = (80 + Math.random() * 20).toFixed(2);

  // Update result
  document.getElementById("result").innerHTML = `
    <h2>Result</h2>
    <p>Status: ${isAdulterated ? "Adulterated ❌" : "Pure ✅"}</p>
    <p>Confidence: ${confidence}%</p>
    <div class="meter">
      <div id="confidenceBar" style="width:${confidence}%"></div>
    </div>
  `;

  // Save history
  history.push({food, status: isAdulterated ? "Adulterated" : "Pure", confidence});

  updateHistory();
}

function updateHistory() {
  const table = document.getElementById("historyTable");

  table.innerHTML = `
    <tr>
      <th>Food</th>
      <th>Status</th>
      <th>Confidence</th>
    </tr>
  `;

  history.forEach(item => {
    table.innerHTML += `
      <tr>
        <td>${item.food}</td>
        <td>${item.status}</td>
        <td>${item.confidence}%</td>
      </tr>
    `;
  });
}

function downloadCSV() {
  let csv = "Food,Status,Confidence\n";

  history.forEach(item => {
    csv += `${item.food},${item.status},${item.confidence}%\n`;
  });

  const blob = new Blob([csv], { type: "text/csv" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "report.csv";
  a.click();
}