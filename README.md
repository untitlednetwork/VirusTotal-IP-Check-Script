# VirusTotal-IP-Check-Script

# Summary
This is what I would consider to be my first side quest since starting the Log(N) Pacific Cyber Range. It is not too uncommon for me to upload IP addresses taken when querying inbound network activity to VirusTotal to see whether or not it's potentially malicious. Obviously, when you have to query multiple IP addresses, this can take quite a while. So I created a Python script to automate these checks. All this work was done while leaving my honeypot VM open to the public internet.

Before running this script, you first will need to set up an account with VirusTotal and acquire an API key to be used in the script.
- [How To](https://www.youtube.com/watch?v=A9IuAOY7KB0)

You will also need to install python on your system, if it isn't already installed.
- [How To](https://www.python.org/downloads/)

# [KQL Query](https://github.com/untitlednetwork/VirusTotal-IP-Check-Script/blob/main/PullRemoteIPs.kql)
I ran this KQL query to to determine which IP addresses were either attempting to or successfully logging into my honeypot. Export the results of the query into a CSV file and save it in the same directory where you want to run the script.

# [CSV Export](https://github.com/untitlednetwork/VirusTotal-IP-Check-Script/blob/main/remoteIPs.csv)

# [Script](https://github.com/untitlednetwork/VirusTotal-IP-Check-Script/blob/main/check_ip_addresses.py)
I inputted a prompt into ChatGPT that said something to the effect of "create a script that will check if a list of IPs in a .csv file are considered malicious by VirusTotal". The resulting script is linked directly above. The only change you will need to make to the script is replacing "API_KEY" with your actual API key (Line 13).

To run the script, make sure the python script is in the same directory as your CSV export.
- Command to run the script: *python3 ./check_ip_addresses.py*

# [Output CSV File](https://github.com/untitlednetwork/VirusTotal-IP-Check-Script/blob/main/IP_Reputation_Report.csv)
After running the script, the resulting script will include detailed information about the reputations of the IPs, including:
- The number of vendors who reported it as malicious, Suspicious, Harmless and Undetected.
- the country of origin.
- The autonomous system number (ASN).
- The associated organization.
- A link to the VirusTotal Webpage for the IP.
