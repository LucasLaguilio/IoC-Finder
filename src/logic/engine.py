import sys

from services.fetchers import (
    fetchAbuseIpDB,
    fetchVirusTotalAnalyser,
    fetchVirusTotalBehavior,
    fetchVirusTotalFiles,
)


def userChoice():
    if len(sys.argv) < 3:
        print("""usage: uv IoC (-h, -v [filename & full filepath], -a [IP address])
      -h for help, -v to use VirusTotal api to verify a file, -a to use AbuseIpDB api for verify an IP, -A for both.     """)
        return

    option: str = sys.argv[1]

    match option:
        case "-h":
            print("""usage: uv IoC (-h, -v, -a)
           -h for help, -v to use VirusTotal api, -a to use AbuseIpDB api, -A for both.     """)
        case "-v":
            filename: str = sys.argv[2]
            filepath: str = sys.argv[3]
            fetchVirusTotalFiles(filename, filepath)
            fetchVirusTotalAnalyser()
            fetchVirusTotalBehavior()
        case "-a":
            target: str = sys.argv[2]
            fetchAbuseIpDB(target)
        case "-A":
            print("nothing still")
        case _:
            print("""usage: uv IoC (-h, -v, -a)
           -h for help, -v to use VirusTotal api, -a to use AbuseIpDB api, -A for both.     """)


def checkCategory(category):
    categories = {
        "1": "DNS Compromise",
        "2": "DNS Poisoning",
        "3": "Fraud Orders",
        "4": "DDoS Attack",
        "5": "FTP Brute-Force",
        "6": "Ping of Death",
        "7": "Phishing",
        "8": "Fraud VoIP",
        "9": "Open Proxy",
        "10": "Web Spam",
        "11": "Email Spam",
        "12": "Blog Spam",
        "13": "VPN IP",
        "14": "Port Scan",
        "15": "Hacking",
        "16": "SQL Injection",
        "17": "Spoofing",
        "18": "Brute-Force",
        "19": "Bad Web Bot",
        "20": "Exploited Host",
        "21": "Web App Attack",
        "22": "SSH",
        "23": "IoT Targeted",
    }
    resolved = {}
    for c in category:
        resolved.update({"id": c, "title": categories.get(f"{c}")})
        
    return str(resolved).strip("{}").replace("'","")