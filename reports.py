import json
import sys
from datetime import datetime
from pathlib import Path


def get_program_directory() -> Path:
    """Retrieve the directory containing the script or executable."""
    if getattr(sys, "frozen", False):
        program_path = Path(sys.executable)
    else:
        program_path = Path(__file__)

    program_path = program_path.resolve()
    program_path = program_path.parent

    return program_path


def get_report_directory() -> Path:
    """Create and return the report storage directory."""
    folder = get_program_directory()
    new_folder = folder / "reports"
    new_folder.mkdir(parents=True, exist_ok=True)
    return new_folder


def generate_report_filename(report_type: str) -> str:
    """Generate a timestamped JSON report filename."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    filename = f"{report_type}_report_{timestamp}.json"
    return filename


def save_report(data: dict, report_type: str) -> Path:
    """Save diagnostic results to a JSON file and return its path."""
    directory = get_report_directory()
    filename = generate_report_filename(report_type)
    file_path = directory / filename
    json_data = json.dumps(data, indent=4)
    file_created = False

    try:
        with file_path.open("x", encoding="utf-8") as file:
            file_created = True
            file.write(json_data)
    except OSError:
        if file_created:
            try:
                file_path.unlink(missing_ok=True)
            except OSError as cleanup_error:
                print("Incomplete report could not be removed")
                print(f"Cleanup failed: {cleanup_error}")
        raise

    return file_path
