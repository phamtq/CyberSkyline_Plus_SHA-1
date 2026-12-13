# Name: Timothy Pham
# Date: 12-11-2026
# Version: v1.0.0
#
# Purpose: To decode this custom file format that contains a log of a service
# and produce output (a file) that Linux command line tools can work on to 
# produce the answer for the challenges.
from datetime import datetime, timezone
import ipaddress

def convertToInt(hex: str) -> int:
    return int(hex, 16)

def convertToASCII(hex: str) -> str:
    result = bytes.fromhex(hex).decode('utf-8')
    return result

def intToIP(decimal: int) -> str:
    return str(ipaddress.ip_address(decimal))

# Open file in read only mode
file = open("raw.hex_output.txt", "r")

# Header output
# - Magic Bytes
fileCheck = file.read(16)

# Check if this is a valid log file
if fileCheck != "91534b590d0a1a0a":
    print("This isn't a custom log file for the challenge!\n")
    file.close()
    exit()

# - Version
version = file.read(2)
version = convertToInt(version)
print(f"Log Version: v{version}")

# - Creation Timestamp
creationTimestamp = file.read(8)
creationTimestamp = convertToInt(creationTimestamp)
print(f"Date: {datetime.fromtimestamp(int(creationTimestamp), \
        timezone.utc).strftime('%Y-%m-%d')}")

# - Hostname length and name
nameLength = file.read(8)
nameLength = convertToInt(nameLength)
name = file.read(nameLength * 2)
name = convertToASCII(name)
print(f"Hostname: {name}")

# - Flag length and name
flagLength = file.read(8)
flagLength = convertToInt(flagLength)
flag = file.read(flagLength * 2)
flag = convertToASCII(flag)
print(f"Flag (may need to be decoded): {flag}", end="\n\n")

## - Number of entries
qtyEntries = file.read(8)
qtyEntries = convertToInt(qtyEntries)

count: int = 0
while count <= qtyEntries:
    try:
        # - Source IP
        sourceIP = file.read(8)
        sourceIP = convertToInt(sourceIP)
        sourceIP = intToIP(sourceIP)
        print(sourceIP, end = "\t")

        # - Destination IP
        destIP = file.read(8)
        destIP = convertToInt(destIP)
        destIP = intToIP(destIP)
        print(destIP, end = "\t")

        # - Entry timestamp
        entryTimestamp = file.read(8)
        entryTimestamp = convertToInt(entryTimestamp)
        print(f"{datetime.fromtimestamp(int(entryTimestamp), \
                timezone.utc).strftime('%Y-%m-%d')}", end="\t")

        # - Bytes transferred
        transferred = file.read(8)
        transferred = convertToInt(transferred)
        print(transferred)
        
        count += 1
    except:
        print("Log output complete!")
        file.close()
        exit()

# Close the file
file.close()
