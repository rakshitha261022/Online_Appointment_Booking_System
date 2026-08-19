/* ==============================================================
   Simple Canvas Bar Chart for Admin Dashboard
   (Pure JavaScript - no external charting library required)
   ============================================================== */

function drawStatusChart(canvasId, labels, values) {
  const canvas = document.getElementById(canvasId);
  if (!canvas) return;

  const ctx = canvas.getContext("2d");
  const width = canvas.width;
  const height = canvas.height;
  const padding = 40;

  ctx.clearRect(0, 0, width, height);

  const maxValue = Math.max(...values, 1);
  const barCount = values.length;
  const gap = 30;
  const chartWidth = width - padding * 2;
  const barWidth = (chartWidth - gap * (barCount - 1)) / barCount;
  const chartHeight = height - padding * 2;

  const colors = ["#ef6c00", "#1565c0", "#2e7d32", "#c62828", "#6c757d"];

  // Draw baseline
  ctx.strokeStyle = "#e0e0e0";
  ctx.beginPath();
  ctx.moveTo(padding, height - padding);
  ctx.lineTo(width - padding, height - padding);
  ctx.stroke();

  values.forEach(function (value, index) {
    const barHeight = (value / maxValue) * chartHeight;
    const x = padding + index * (barWidth + gap);
    const y = height - padding - barHeight;

    // Bar
    ctx.fillStyle = colors[index % colors.length];
    ctx.beginPath();
    ctx.roundRect ? ctx.roundRect(x, y, barWidth, barHeight, 6) : ctx.rect(x, y, barWidth, barHeight);
    ctx.fill();

    // Value label on top of bar
    ctx.fillStyle = "#333";
    ctx.font = "13px Segoe UI";
    ctx.textAlign = "center";
    ctx.fillText(value, x + barWidth / 2, y - 8);

    // Category label below bar
    ctx.fillStyle = "#555";
    ctx.font = "12px Segoe UI";
    ctx.fillText(labels[index], x + barWidth / 2, height - padding + 18);
  });
}
