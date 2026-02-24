import pandas as pd
import matplotlib.pyplot as plt

log_file = "/var/log/snort/alert_json.txt"

# Load JSON log
with open(log_file, 'r') as f:
    df = pd.read_json(f, lines=True)

print("Total Alerts:", len(df))

# ----------------------------
# Extract Source IP and Port
# ----------------------------
df[['src_ip', 'src_port']] = df['src_ap'].str.split(':', expand=True)
df[['dst_ip', 'dst_port']] = df['dst_ap'].str.split(':', expand=True)

# ----------------------------
# Convert timestamp
# ----------------------------
df['timestamp'] = pd.to_datetime(df['timestamp'], format='%m/%d-%H:%M:%S.%f')

# ----------------------------
# Top Source IPs
# ----------------------------
plt.figure()
df['src_ip'].value_counts().head(5).plot(kind='bar')
plt.title("Top 5 Source IPs")
plt.xlabel("Source IP")
plt.ylabel("Alert Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
