import json

def read_bad_domains(filename):
    bad_domains = set()
    try:
        with open(filename, "r") as f:
            for line in f:
                bad_domains.add(line.strip())
    except FileNotFoundError:
        print("File not found")
    return bad_domains

def read_jsonl(filename):
    logs = []
    try: 
        with open(filename, "r") as f:
            for line in f:
                logs.append(json.loads(line))
    except FileNotFoundError:
        print("File not found")
    return logs


def infected_apps(bad_domains, dns_logs, app_logs):
    infected_ips = set()
    for log in dns_logs:
        if log["domain"] in bad_domains:
            infected_ips.add(log["ip"])
    
    infected_apps_set = set()
    for log in app_logs:
        if log["dst_ip"] in infected_ips:
            infected_apps_set.add(log["app"])
    return infected_apps_set

def main():
    bad_domains = read_bad_domains("bad_domains.txt")
    dns_logs = read_jsonl("dns_logs.jsonl")
    app_logs = read_jsonl("app_network_logs.jsonl")
    infected_appss = infected_apps(bad_domains, dns_logs, app_logs)
    print(infected_appss)

if __name__ == "__main__":
    main()

