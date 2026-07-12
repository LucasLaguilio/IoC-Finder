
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
    try:  
        _ = ipaddress.ip_address(ioc_target)
    except ValueError as e:
        print("Error: ", e)
        raise
        
    params = {'ipAddress': ioc_target}
    headers = {'accept': 'application/json', 'Key': abuseDB_Key}
    response = requests.get("https://api.abuseipdb.com/api/v2/check", headers=headers, params=params)
    data = response.json() 
    ip_data = data.get("data", {})

    for key, value in ip_data.items():
          print(f"{key}: {value}")
          generate_report(key,value)
         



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

    
