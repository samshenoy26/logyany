import json

bad_domains = set()

with open("bad_domains.txt", "r") as f:
    for line in f:
        bad_domains.add(line.strip())

dns_logs = []

with open("dns_logs.jsonl", 'r') as f:
    for line in f:
        dns_logs.append(json.loads(line))

app_network_logs = []

with open("app_network_logs.jsonl", 'r') as f:
    for line in f:
        app_network_logs.append(json.loads(line))

infected_ips = set()

for log in dns_logs:
    if log["domain"] in bad_domains:
        infected_ips.add(log["ip"])

infected_apps = set()

for log in app_network_logs:
    if log["dst_ip"] in infected_ips:
        infected_apps.add(log["app"])

print(infected_apps)