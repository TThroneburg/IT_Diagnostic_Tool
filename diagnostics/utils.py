from collections.abc import Callable


def safe_diagnostic(func: Callable[[], dict | str], name: str) -> dict | str:
    """Run a diagnostic and return structured errors if it fails."""
    try:
        return func()
    except Exception as e:
        return {
            "Status": "Error",
            "Message": f"{name} diagnostic failed",
            "Details": str(e),
        }


def bytes_to_gib(bytes_val: int) -> float:
    """Convert bytes to gibibytes, rounded to two decimal places."""
    return round(bytes_val / (1024**3), 2)
