import csv
import requests
import time
import os
import ipaddress

os.environ["VT_API_KEY"] = "API_KEY" # Replace with your actual VirusTotal API key
API_KEY = os.getenv("VT_API_KEY")

# Define input and output files
INPUT_FILE = "remoteIPs.csv"
OUTPUT_FILE = "IP_Reputation_Report.csv"

BASE_URL = "https://www.virustotal.com/api/v3/ip_addresses"

if not API_KEY:
    raise SystemExit("VirusTotal API key is missing.")

HEADERS = {
    "x-apikey": API_KEY
}


def check_ip(ip):

    response = requests.get(
        f"{BASE_URL}/{ip}",
        headers=HEADERS,
        timeout=30
    )

    response.raise_for_status()

    attributes = response.json()["data"]["attributes"]
    stats = attributes.get("last_analysis_stats", {})

    malicious = stats.get("malicious", 0)
    suspicious = stats.get("suspicious", 0)
    harmless = stats.get("harmless", 0)
    undetected = stats.get("undetected", 0)

    if malicious > 0:
        classification = "Reported Malicious"
    elif suspicious > 0:
        classification = "Reported Suspicious"
    elif harmless > 0:
        classification = "No Malicious Detections"
    else:
        classification = "Insufficient Data"

    return {
        "IP": ip,
        "Classification": classification,
        "Malicious": malicious,
        "Suspicious": suspicious,
        "Harmless": harmless,
        "Undetected": undetected,
        "Reputation": attributes.get("reputation", ""),
        "Country": attributes.get("country", ""),
        "ASN": attributes.get("asn", ""),
        "Organization": attributes.get("as_owner", ""),
        "VirusTotal_URL":
            f"https://www.virustotal.com/gui/ip-address/{ip}",
        "Error": ""
    }


# Read and validate IP addresses
ips = set()

with open(INPUT_FILE, "r", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file)

    for row in reader:

        raw_ip = row["RemoteIP"].strip()

        try:
            address = ipaddress.ip_address(raw_ip)

            if address.is_global:
                ips.add(str(address))
            else:
                print(f"Skipping non-public IP: {raw_ip}")

        except ValueError:
            print(f"Invalid IP address: {raw_ip}")


# Define report columns
fieldnames = [
    "IP",
    "Classification",
    "Malicious",
    "Suspicious",
    "Harmless",
    "Undetected",
    "Reputation",
    "Country",
    "ASN",
    "Organization",
    "VirusTotal_URL",
    "Error"
]


# Query VirusTotal and generate report
with open(
    OUTPUT_FILE,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()

    for index, ip in enumerate(sorted(ips), start=1):

        print(f"[{index}/{len(ips)}] Checking {ip}")

        try:
            result = check_ip(ip)

            writer.writerow(result)

            print(
                f"  Classification: {result['Classification']}"
                f" | Malicious detections: {result['Malicious']}"
            )

        except requests.RequestException as error:

            print(f"  Lookup failed: {error}")

            writer.writerow({
                "IP": ip,
                "Classification": "Lookup Failed",
                "Error": str(error)
            })

        file.flush()

        # Stay below four requests per minute
        if index < len(ips):
            time.sleep(16)


print(f"\nReport saved to {OUTPUT_FILE}")