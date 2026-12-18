#!/var/ossec/framework/python/bin/python3
import sys
import json
import requests
from socket import socket, AF_UNIX, SOCK_DGRAM
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

misp_base_url = "https://192.168.1.8:8443/attributes/restSearch/"
misp_api_auth_key = "YOUR_MISP_API_KEY"
misp_headers = {
    "Authorization": misp_api_auth_key,
    "Accept": "application/json",
    "Content-Type": "application/json",
}
socket_addr = "/var/ossec/queue/sockets/queue"

def send_event(msg, agent=None):
    if not agent or agent.get("id") == "000":
        string = "1:misp:{0}".format(json.dumps(msg))
    else:
        string = "1:[{0}] ({1}) {2}->misp:{3}".format(
            agent["id"], agent["name"], agent.get("ip", "any"), json.dumps(msg)
        )
    sock = socket(AF_UNIX, SOCK_DGRAM)
    sock.connect(socket_addr)
    sock.send(string.encode())
    sock.close()

def query_misp(value):
    payload = {"returnFormat": "json", "value": value}
    try:
        r = requests.post(misp_base_url, headers=misp_headers, json=payload, verify=False, timeout=10)
        if r.status_code == 200:
            data = r.json().get("response", {}).get("Attribute", [])
            if data:
                return data[0]
    except Exception:
        pass
    return None

def main():
    alert_file = sys.argv[1]
    with open(alert_file) as f:
        alert = json.load(f)

    ioc = None
    win_event = alert.get("data", {}).get("win", {}).get("eventdata", {})
    syscheck = alert.get("syscheck", {})

    if win_event.get("queryName"):
        ioc = win_event["queryName"]
    elif win_event.get("destinationIp"):
        ioc = win_event["destinationIp"]
    elif syscheck.get("sha256_after"):
        ioc = syscheck["sha256_after"]
    elif syscheck.get("md5_after"):
        ioc = syscheck["md5_after"]
    elif win_event.get("commandLine"):
        parts = win_event["commandLine"].strip().split()
        if len(parts) > 1:
            ioc = parts[-1].strip('"')

    if not ioc:
        sys.exit(0)

    match = query_misp(ioc)
    if match:
        output = {
            "integration": "misp",
            "misp": {
                "event_id": match.get("event_id"),
                "category": match.get("category"),
                "type": match.get("type"),
                "value": match.get("value"),
                "source_alert_id": alert.get("id"),
            },
        }
        send_event(output, alert.get("agent"))

if __name__ == "__main__":
    main()
