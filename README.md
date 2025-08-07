This project simulates and visualizes cybersecurity vulnerability and log data by integrating **Nessus** (vulnerability scan data) and **Splunk** (event log data) using Python.

## 🚀 Features
- Merged Nessus and Splunk logs by IP host
- Exported consolidated data to Excel for audit & tracking
- Created interactive visualizations using Plotly:
  - 📊 Vulnerability count by severity
  - 🧩 Vulnerability distribution by host
- Generated a dynamic HTML dashboard for easy web viewing

## 🛠️ Tools & Libraries
- Python, Pandas
- Plotly Express & Graph Objects
- Excel (`to_excel`) export
- HTML report (`write_html`) generation

## 📁 Output Files
- `central_vulnerability_dashboard.xlsx`
- `vulnerability_dashboard.html`
