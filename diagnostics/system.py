## IMPORTS ##

import platform
import psutil
from collections.abc import Callable


## HELPER FUNCTIONS##

def bytes_to_gib(bytes_val: int) -> float:
    return round(bytes_val / (1024**3), 2)


def safe_diagnostic(func: Callable[[], dict], name: str) -> dict:
    try:
        return func()
    except Exception as e:
        return{
            "Status": "Error",
            "Message": f"{name} diagnostic failed",
            "Details": str(e)
            }


## DIAGNOSTICS FUNCTIONS ##
    
def get_os() -> dict[str,str]:
    os_name = platform.system()
    os_release = platform.release()
    os_version = platform.version()
    os_machine = platform.machine()
    
    return {
        "OS": os_name,
        "Release": os_release,
        "Version": os_version,
        "Machine": os_machine
        }


def get_cpu() -> dict [str,str | int | float | None]:
    processor_name = platform.processor()
    physical_cpu = psutil.cpu_count(logical=False)
    logical_cpu = psutil.cpu_count(logical=True)
    cpu_utilization = psutil.cpu_percent(interval=1)
    
    return {
        "Processor": processor_name,
        "Physical Cores": physical_cpu,
        "Logical Cores": logical_cpu,
        "CPU Usage": cpu_utilization
        }


def get_ram() -> dict[str,float]:
    memory = psutil.virtual_memory()
    total_ram = bytes_to_gib(memory.total)
    available_ram = bytes_to_gib(memory.available)
    used_ram = bytes_to_gib(memory.used)
    ram_usage = round(memory.percent, 2)
    
    return {
        "Total Ram (GiB)": total_ram,
        "Available RAM (GiB)": available_ram,
        "Used RAM (GiB)": used_ram,
        "RAM Usage (%)": ram_usage
        }


def get_storage() -> dict[str, str | float]:
    disk = psutil.disk_usage("C:\\")
    total_disk = bytes_to_gib(disk.total)
    used_disk = bytes_to_gib(disk.used)
    free_disk = bytes_to_gib(disk.free)
    disk_usage = round(disk.percent, 2)
    
    return{
        "Drive": "C:",
        "Total disk space (GiB)": total_disk,
        "Used disk space (GiB)": used_disk,
        "Free disk space (GiB)": free_disk,
        "Disk Usage (%)": disk_usage
        }


def run_system_diagnostics() -> dict[str,dict]:
    return {
        "OS": safe_diagnostic(get_os, "OS"),
        "CPU": safe_diagnostic(get_cpu, "CPU"),
        "RAM": safe_diagnostic(get_ram, "RAM"),
        "Storage": safe_diagnostic(get_storage, "Storage")
        }

