bad_domains = ["evil.com", "malware.net"]

dns_logs = [
    {"host": "host1", "domain": "google.com"},
    {"host": "host2", "domain": "evil.com"},
    {"host": "host3", "domain": "openai.com"},
    {"host": "host2", "domain": "malware.net"},
]

app_logs = [
    {"host": "host1", "app": "billing-service"},
    {"host": "host2", "app": "checkout-service"},
    {"host": "host3", "app": "search-service"},
]

infected_hosts = set()

for log in dns_logs:
    if log["domain"] in bad_domains:
        infected_hosts.add(log["host"])

print(infected_hosts)

infected_apps = set()

for log in app_logs:
    if log["host"] in infected_hosts:
        infected_apps.add(log["app"])

print(infected_apps)