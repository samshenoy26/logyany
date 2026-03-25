dns_logs = [
    {"host": "host1", "domain": "google.com", "ip": "8.8.8.8"},
    {"host": "host2", "domain": "evil.com", "ip": "10.0.0.5"},
    {"host": "host3", "domain": "openai.com", "ip": "1.1.1.1"},
    {"host": "host2", "domain": "malware.net", "ip": "10.0.0.5"},
]

app_network_logs = [
    {"app": "billing-service", "dst_ip": "8.8.8.8"},
    {"app": "checkout-service", "dst_ip": "10.0.0.5"},
    {"app": "search-service", "dst_ip": "1.1.1.1"},
]

bad_domains = {"evil.com", "malware.net"}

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