import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ----------------------------
# 1. Simulated Nessus Vulnerability Data
# ----------------------------
nessus_data = [
    {"host": "192.168.1.10", "vuln": "CVE-2023-1234", "severity": "High", "plugin": "SSL Weak Cipher"},
    {"host": "192.168.1.11", "vuln": "CVE-2024-5678", "severity": "Medium", "plugin": "Outdated OpenSSH"},
    {"host": "192.168.1.12", "vuln": "CVE-2025-2222", "severity": "Critical", "plugin": "Remote Code Execution"},
    {"host": "192.168.1.13", "vuln": "CVE-2025-3333", "severity": "Low", "plugin": "Information Disclosure"}
]
nessus_df = pd.DataFrame(nessus_data)

# ----------------------------
# 2. Simulated Splunk Logs
# ----------------------------
splunk_logs = [
    {"host": "192.168.1.10", "event": "Failed Login Attempt", "timestamp": "2025-08-05 10:00:00"},
    {"host": "192.168.1.11", "event": "Suspicious Port Scan", "timestamp": "2025-08-05 10:05:00"},
    {"host": "192.168.1.12", "event": "Malware Alert", "timestamp": "2025-08-05 10:10:00"},
    {"host": "192.168.1.14", "event": "Firewall Block", "timestamp": "2025-08-05 10:15:00"}
]
splunk_df = pd.DataFrame(splunk_logs)

# ----------------------------
# 3. Merge Nessus + Splunk Data
# ----------------------------
merged_df = pd.merge(nessus_df, splunk_df, on="host", how="outer")
merged_df.to_excel("central_vulnerability_dashboard.xlsx", index=False)

print("✅ Central vulnerability dashboard Excel created: central_vulnerability_dashboard.xlsx")

# ----------------------------
# 4. Create Visual Dashboards
# ----------------------------

# Vulnerability count by severity
severity_count = merged_df['severity'].value_counts().reset_index()
severity_count.columns = ['Severity', 'Count']

fig1 = px.bar(severity_count, x='Severity', y='Count', color='Severity',
              title="Vulnerability Count by Severity",
              text='Count')
fig1.update_traces(textposition='outside')

# Hosts with most vulnerabilities
host_count = merged_df['host'].value_counts().reset_index()
host_count.columns = ['Host', 'Vulnerability Count']

fig2 = px.pie(host_count, names='Host', values='Vulnerability Count',
              title="Vulnerabilities by Host")

# Combine into a single HTML dashboard
fig_dashboard = go.Figure()
fig1.write_html("vulnerability_dashboard.html", include_plotlyjs='cdn', full_html=True)
fig2.write_html("vulnerability_dashboard.html", include_plotlyjs='cdn', full_html=False)

print("✅ Interactive vulnerability dashboard created: vulnerability_dashboard.html")