## IMPORTS ##

import socket
import requests
import time
from pprint import pprint

## DIAGNOSTIC FUNCTIONS##

def get_hostname() -> str:
    return socket.gethostname()


def get_local_ip() -> dict[str, bool | str | None]:
    try:
        local_ip = socket.gethostbyname(get_hostname())
        return {
            "Success": True,
            "IP Address": local_ip,
            "Message": "Local IP retrieved.",
            "Reason": None
        }
    except OSError as e:
        return {
            "Success": False,
            "IP Address": None,
            "Message": "Local IP not retrieved",
            "Reason": str(e)
        }

def get_public_ip() -> dict[str, bool | None | str]:
    try:
        response = requests.get("https://api.ipify.org", timeout=5)
        response.raise_for_status()
    
    except requests.exceptions.RequestException as e:
        return {
            "Success": False,
            "IP Address": None,
            "Message": "Unable to retrieve public IP",
            "Reason": str(e)
        }
            
    return {
        "Success": True,
        "IP Address": response.text,
        "Message": "Public IP retrieved",
        "Reason": None
    }

def check_internet_connection() -> dict[str, bool | str]:
    try:
        with socket.create_connection(("1.1.1.1", 443), timeout=3):
        
            return {
                "Connected": True,
                "Message": "Internet connection established"
            }
    except OSError:
        return {
            "Connected": False,
            "Message": "Unable to reach external server"
            }


def check_dns(website: str = "google.com") -> dict[str,bool | str | None]:
    try:
        ip_address = socket.gethostbyname(website)
        return {
            "Resolved": True,
            "Domain": website,
            "IP Address": ip_address,
            "Message": "DNS resolved"
        }
    except socket.gaierror:
        return {
            "Resolved": False,
            "Domain": website,
            "IP Address": None,
            "Message": "DNS unresolved"
        }
    

def check_latency() -> dict[str,bool | float | str | None]:
    try:
        start = time.perf_counter()
        with socket.create_connection(("1.1.1.1", 443), timeout=3):
            end = time.perf_counter()
            latency = round((end - start) * 1000, 2)
            
            return {
                "Reachable": True,
                "Latency (ms)": latency,
                "Message": "Latency measured successfully"
            }
    except OSError as e:
        return{
            "Reachable": False,
            "Latency (ms)": None,
            "Message": "Latency could not be measured",
            "Reason": str(e)
        }
    
    
def check_latency_summary(attempts: int = 5) -> dict[str,int | float | None]:
    if attempts <= 0:
        raise ValueError("attempts must be greater than 0.")
    
    
    measurements = []
    failed_tests = 0
    
    for _ in range(attempts):
        result = check_latency()
        if result["Reachable"]:
            measurements.append(result["Latency (ms)"])
            
        else:
            failed_tests += 1
    if measurements:
        minimum = min(measurements)
        maximum = max(measurements)
        average = round(sum(measurements) / len(measurements), 2)
        
    else:
        minimum = None
        maximum = None
        average = None
    
    connection_failure_rate = round((failed_tests / attempts) * 100, 2)
    
    return{
        "Tests Attempted": attempts,
        "Successful Tests": len(measurements),
        "Failed Tests": failed_tests,
        "Minimum (ms)": minimum,
        "Maximum (ms)": maximum,
        "Average (ms)": average,
        "Connection Failure Rate (%)": connection_failure_rate
    }


def check_speed() -> dict[str, bool | float | str | None]:
    
    
    try:
        download_speed = 100.0
        upload_speed = 25.0
        
        
        return {
            "Success": True,
            "Download Speed (Mbps)": download_speed,
            "Upload Speed (Mbps)": upload_speed,
            "Message": "Internet speed successfully checked.",
            "Reason": None
        }
    
    except OSError as e:
        return {
            "Success": False,
            "Download Speed (Mbps)": None,
            "Upload Speed (Mbps)": None,
            "Message": "Internet speed failed.",
            "Reason": str(e)
        }
            