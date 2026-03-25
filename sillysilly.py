domains = ["google.com", "evil.com", "openai.com"]
bad_domains = ["evil.com", "malware.net"]
matched_domains = []

for domain in domains:
    if domain in bad_domains:
        matched_domains.append(domain)

print(matched_domains)


host_to_app = {
    "host1": "billing",
    "host2": "checkout"
}

for host in host_to_app:
    print(host)

for app in host_to_app.values():
    print(app)

for host, app in host_to_app.items():
    print(host, "runs", app)

dns_logs = [
    {"host": "host1", "domain": "google.com"},
    {"host": "host2", "domain": "evil.com"},
    {"host": "host3", "domain": "openai.com"}
]

for log in dns_logs:
    print(log)

for log in dns_logs:
    print(log["host"], log["domain"])

infected_hosts = []

for log in dns_logs:
    if log["domain"] in bad_domains:
        infected_hosts.append(log["host"])

print(infected_hosts)