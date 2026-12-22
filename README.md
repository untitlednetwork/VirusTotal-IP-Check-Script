# VirusTotal-IP-Check-Script

# Summary
This is what I would consider to be my first side quest since starting the Log(N) Pacific Cyber Range. It is not too uncommon for me to upload IP addresses taken when querying inbound network activity to VirusTotal to see whether or not it's potentially malicious. Obviously, when you have to query multiple IP addresses, this can take quite a while. So I created a Python script to automate these checks. All this work was done while leaving my honeypot VM open to the public internet.

Before running this script, you first will need to set up an account with VirusTotal and acquire an API key to be used in the script.
- [How To}(https://www.youtube.com/watch?v=A9IuAOY7KB0)

# [KQL Query](https://github.com/untitlednetwork/VirusTotal-IP-Check-Script/blob/main/PullRemoteIPs.kql)
I ran this KQL query to to determine which IP addresses were either attempting to or successfully logging into my honeypot. Export the results of the query into a CSV file and save it in the same directory where you want to run the script.

# [CSV Export](https://github.com/untitlednetwork/VirusTotal-IP-Check-Script/blob/main/PullRemoteIPs.kql)

# Script

# Output CSV File

