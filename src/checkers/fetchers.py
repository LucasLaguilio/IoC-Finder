import os
from dotenv import load_dotenv
import requests
import ipaddress

load_dotenv()

ip = '8.8.8.8'
api_key = os.getenv("API_KEY")

def fetchAbuseIpDB():
    params = {'ipAddress': ip}
    headers = {'accept': 'application/json', 'Key': api_key}
    response =  requests.get("https://api.abuseipdb.com/api/v2/check", headers=headers, params=params)
    data  = response.json()
    print(data["data"])