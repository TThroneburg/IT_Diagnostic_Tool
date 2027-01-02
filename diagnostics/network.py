import re
import socket
import subprocess
import time

import requests

from diagnostics.utils import safe_diagnostic


def get_hostname() -> str:
    """Retrieve the local computer hostname."""
    return socket.gethostname()


def get_local_ip() -> dict[str, bool | str | None]:
    """Retrieve the local IPv4 address using hostname resolution."""
    try:
        local_ip = socket.gethostbyname(get_hostname())
        return {
            "Success": True,
            "IP Address": local_ip,
            "Message": "Local IP retrieved.",
            "Reason": None,
        }
    except OSError as e:
        return {
            "Success": False,
            "IP Address": None,
            "Message": "Local IP not retrieved",
            "Reason": str(e),
        }


def get_public_ip() -> dict[str, bool | str | None]:
    """Retrieve the public IP address using an external service."""
    try:
        response = requests.get("https://api.ipify.org", timeout=5)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        return {
            "Success": False,
            "IP Address": None,
            "Message": "Unable to retrieve public IP",
            "Reason": str(e),
        }

    return {
        "Success": True,
        "IP Address": response.text,
        "Message": "Public IP retrieved",
        "Reason": None,
    }


def check_internet_connection() -> dict[str, bool | str]:
    """Check external connectivity using a TCP connection."""
    try:
        with socket.create_connection(("1.1.1.1", 443), timeout=3):
            return {
                "Connected": True,
                "Message": "Internet connection established",
            }
    except OSError:
        return {
            "Connected": False,
            "Message": "Unable to reach external server",
        }


def check_dns(website: str = "google.com") -> dict[str, bool | str | None]:
    """Check DNS resolution for the specified domain."""
    try:
        ip_address = socket.gethostbyname(website)
        return {
            "Resolved": True,
            "Domain": website,
            "IP Address": ip_address,
            "Message": "DNS resolved",
        }
    except socket.gaierror:
        return {
            "Resolved": False,
            "Domain": website,
            "IP Address": None,
            "Message": "DNS unresolved",
        }


def check_latency() -> dict[str, bool | float | str | None]:
    """Measure TCP connection latency in milliseconds."""
    try:
        start = time.perf_counter()
        with socket.create_connection(("1.1.1.1", 443), timeout=3):
            end = time.perf_counter()
            latency = round((end - start) * 1000, 2)

            return {
                "Reachable": True,
                "Latency (ms)": latency,
                "Message": "Latency measured successfully",
            }
    except OSError as e:
        return {
            "Reachable": False,
            "Latency (ms)": None,
            "Message": "Latency could not be measured",
            "Reason": str(e),
        }


def check_latency_summary(attempts: int = 5) -> dict[str, int | float | None]:
    """Summarize TCP latency and connection failure statistics."""
    if attempts <= 0:
        raise ValueError("attempts must be greater than 0.")

    measurements: list[float] = []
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

    return {
        "Tests Attempted": attempts,
        "Successful Tests": len(measurements),
        "Failed Tests": failed_tests,
        "Minimum (ms)": minimum,
        "Maximum (ms)": maximum,
        "Average (ms)": average,
        "Connection Failure Rate (%)": connection_failure_rate,
    }


def check_packet_loss(
    host: str = "1.1.1.1",
    attempts: int = 10,
) -> dict[str, bool | int | float | str | None]:
    """Measure ICMP packet loss using the Windows ping command."""
    if attempts <= 0:
        raise ValueError("attempts must be greater than 0.")

    try:
        result = subprocess.run(
            ["ping", "-n", str(attempts), host],
            capture_output=True,
            text=True,
            timeout=60,
        )
    except OSError as e:
        return {
            "Success": False,
            "Host": host,
            "Packets Sent": None,
            "Packets Received": None,
            "Packets Lost": None,
            "Packet Loss (%)": None,
            "Message": "Packet loss test failed due to OSError.",
            "Reason": str(e),
        }
    except subprocess.TimeoutExpired as e:
        return {
            "Success": False,
            "Host": host,
            "Packets Sent": None,
            "Packets Received": None,
            "Packets Lost": None,
            "Packet Loss (%)": None,
            "Message": "Packet loss test failed due to Timeout.",
            "Reason": str(e),
        }

    match = re.search(
        r"Sent = (\d+), Received = (\d+), Lost = (\d+)",
        result.stdout,
    )

    if match:
        sent = int(match.group(1))
        received = int(match.group(2))
        lost = int(match.group(3))

        if sent <= 0:
            return {
                "Success": False,
                "Host": host,
                "Packets Sent": sent,
                "Packets Received": received,
                "Packets Lost": lost,
                "Packet Loss (%)": None,
                "Message": "Packets sent must be greater than 0",
                "Reason": (
                    "Cannot calculate packet loss with "
                    "non-positive packet count."
                    ),
            }

        packet_loss = round((lost / sent) * 100, 2)

        return {
            "Success": True,
            "Host": host,
            "Packets Sent": sent,
            "Packets Received": received,
            "Packets Lost": lost,
            "Packet Loss (%)": packet_loss,
            "Message": "Packet loss test completed.",
            "Reason": None,
        }
    else:
        return {
            "Success": False,
            "Host": host,
            "Packets Sent": None,
            "Packets Received": None,
            "Packets Lost": None,
            "Packet Loss (%)": None,
            "Message": "Packet loss test failed.",
            "Reason": (
                result.stderr.strip()
                or "Unable to parse packet statistics."
            ),
        }


def run_network_diagnostics() -> dict[str, dict | str]:
    """Run all network diagnostics with isolated error handling."""
    return {
        "Hostname": safe_diagnostic(get_hostname, "Hostname"),
        "Local IP": safe_diagnostic(get_local_ip, "Local IP"),
        "Public IP": safe_diagnostic(get_public_ip, "Public IP"),
        "Internet Connection": safe_diagnostic(
            check_internet_connection, "Internet Connection"
        ),
        "DNS": safe_diagnostic(check_dns, "DNS"),
        "Latency": safe_diagnostic(check_latency, "Latency"),
        "Latency Summary": safe_diagnostic(
            check_latency_summary, "Latency Summary"
        ),
        "Packet Loss": safe_diagnostic(check_packet_loss, "Packet Loss"),
    }
