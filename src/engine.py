import sys
from time import sleep
from checkers.fetchers import fetchAbuseIpDB, fetchVirusTotalAnalyser, fetchVirusTotalBehavior, fetchVirusTotalFiles

def userChoice():
    if len(sys.argv) < 3:
       print("""usage: uv IoC (-h, -v [filename & full filepath], -a [IP address]) 
      -h for help, -v to use VirusTotal api to verify a file, -a to use AbuseIpDB api for verify an IP, -A for both.     """) 
       return 

    option:str = sys.argv[1]
    
 
    
    
    match option:
        case "-h": 
            print("""usage: uv IoC (-h, -v, -a) 
           -h for help, -v to use VirusTotal api, -a to use AbuseIpDB api, -A for both.     """) 
        case "-v": 
            filename: str = sys.argv[2]
            filepath: str = sys.argv[3]
            fetchVirusTotalFiles(filename,filepath)
            fetchVirusTotalAnalyser()
            fetchVirusTotalBehavior()
        case "-a":
            target:str = sys.argv[2]
            fetchAbuseIpDB(target)
        case "-A": 
            print("nothing still")
        case _:
            print("""usage: uv IoC (-h, -v, -a) 
           -h for help, -v to use VirusTotal api, -a to use AbuseIpDB api, -A for both.     """) 
            
    
        


        
        
        

