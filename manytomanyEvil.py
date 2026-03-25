bad_domains = {"evil.com", "malware.net"}

dns_logs = [
    {"host": "host1", "domain": "google.com",  "ip": "8.8.8.8"},
    {"host": "host2", "domain": "evil.com",    "ip": "10.0.0.5"},
    {"host": "host3", "domain": "evil.com",    "ip": "10.0.0.5"},
    {"host": "host2", "domain": "malware.net","ip": "10.0.0.6"},
]

app_deployments = [
    {"host": "host1", "app": "billing"},
    {"host": "host1", "app": "auth"},
    {"host": "host2", "app": "checkout"},
    {"host": "host2", "app": "auth"},
    {"host": "host3", "app": "search"},
    {"host": "host3", "app": "recommendation"},
]

app_network_logs = [
    {"app": "billing", "dst_ip": "8.8.8.8"},
    {"app": "auth", "dst_ip": "10.0.0.5"},
    {"app": "checkout", "dst_ip": "10.0.0.5"},
    {"app": "search", "dst_ip": "1.1.1.1"},
    {"app": "recommendation", "dst_ip": "10.0.0.6"},
]

infected_ips = set()

for log in dns_logs:
    if log["domain"] in bad_domains:
        infected_ips.add(log["ip"])

print(infected_ips)

infected_apps = set()

for log in app_network_logs:
    if log["dst_ip"] in infected_ips:
        infected_apps.add(log["app"])

print(infected_apps)