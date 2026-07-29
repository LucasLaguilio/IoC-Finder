import os
import sys
from time import sleep
import requests
import ipaddress
from dotenv import load_dotenv
from reporter.html_report import generate_report


_ = load_dotenv()

abuseDB_Key = os.getenv("abuseDB_Key", "")
virusTotal_Key = os.getenv("virusTotal_Key", "")

analysis_id = None


if abuseDB_Key == "" or virusTotal_Key == "":
    print("API key missing, provide the AbuseIpDB key.")
    sys.exit(1)



def fetchAbuseIpDB(ioc_target: str):
    from logic.engine import checkCategory
    try:
        _ = ipaddress.ip_address(ioc_target)
    except ValueError as e:
        print("Error: ", e)
        raise

    params = {
        'ipAddress': ioc_target,
        'verbose': 'true'
    }
    headers = {
        'accept': 'application/json',
        'Key': abuseDB_Key
    }
    response = requests.get("https://api.abuseipdb.com/api/v2/check", headers=headers, params=params)
    json = response.json()
    data = json.get("data", {})



    print("=" * 50)
    print(f"IP Address:   {data.get('ipAddress')}")
    print(f"Country:      {data.get('countryName')} ({data.get('countryCode')})")
    print(f"ISP / Domain: {data.get('isp')} / {data.get('domain')}")
    print(f"Confidence:   {data.get('abuseConfidenceScore')}%")
    print(f"Total Reports in the last 30 days: {data.get('totalReports')}")
    print("=" * 50)
    # for key, value in data.items():
    #           generate_report(key,value)

    reports = data.get("reports", [])
    if reports:
        print("\nRecent Reports Log:")
        for report in reports[:10]:
            
            print("-" * 50)
            print(f"- [{report.get('reportedAt')}] Reporter Country: {report.get('reporterCountryName')}")
            comment = report.get('comment', '').split('\n')[0]
            print(f"  Comment: {comment[:200]}...")
            category = report.get('categories')
            print("  Categories:", checkCategory(category=category))
    else:
        print("\nNo detailed reports found.")



def fetchVirusTotalFiles(filename:str, filepath:str) :
        global analysis_id
        urlFiles = "https://www.virustotal.com/api/v3/files"
        file = { "file": (filename, open(filepath, "rb"), "application/octet-stream") }
        headers = {
            "accept": "application/json",
            "x-apikey": virusTotal_Key
        }

        response = requests.post(urlFiles, files=file, headers=headers)
        data = response.json()
        analysis_id = data["data"]["id"]




def fetchVirusTotalAnalyser():
    global hash

    urlAnalyser = f"https://www.virustotal.com/api/v3/analyses/{analysis_id}"
    headersAnalyser = {"accept": "application/json", "x-apikey": virusTotal_Key}
    while True:
         responseAnalyser = requests.get(urlAnalyser, headers=headersAnalyser)
         data = responseAnalyser.json()
         status = data["data"]["attributes"]["status"]

         print(f"[*] Analysis Status: {status}...")

         if status == "completed":
             hash = data["meta"]["file_info"]["sha256"]
             print("[+] Analysis finished with success \n")
             break
    data = responseAnalyser.json()
    hash = data["meta"]["file_info"]["sha256"]
    print("\n------File Analysis------\n",responseAnalyser.json())



def fetchVirusTotalBehavior():
   urlAnalyser = f"https://www.virustotal.com/api/v3/files/{hash}/behaviour_summary"
   headersAnalyser = {"accept": "application/json", "x-apikey": virusTotal_Key}
   responseAnalyser = requests.get(urlAnalyser, headers=headersAnalyser)
   print("\n------File Behavior--------\n", responseAnalyser.json())
