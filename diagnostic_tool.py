from pprint import pprint

from diagnostics.network import run_network_diagnostics
from diagnostics.speed_test import check_speed
from diagnostics.system import run_system_diagnostics
from reports import save_report


def main() -> None:
    """Start the diagnostic application."""
    main_menu()


def run_full_diagnostics() -> dict[str, dict]:
    """Run system and network diagnostics."""
    return {
        "System": run_system_diagnostics(),
        "Network": run_network_diagnostics(),
    }


def prompt_save_report(data: dict, report_type: str) -> None:
    """Prompt the user to optionally save diagnostic results."""
    while True:
        save_choice = input(
            "Would you like to save this diagnostic report? (Y/N):  "
        )
        save_choice = save_choice.strip().lower()
        if save_choice == "y":
            break
        elif save_choice == "n":
            return
        else:
            print("Invalid selection. Please enter Y or N.")

    try:
        saved_path = save_report(data, report_type)
        print("Report saved successfully!")
        print(f"Location: {saved_path}")

    except (OSError, TypeError, ValueError) as e:
        print("Failed to save diagnostic report.")
        print(f"Reason: {e}")


def main_menu() -> None:
    """Display the main menu and process user selections."""
    while True:
        print("===========================")
        print("IT DIAGNOSTICS TOOL V1.0")
        print("===========================")
        print("1. Run Full Diagnostics")
        print("2. Run System Diagnostics")
        print("3. Run Network Diagnostics")
        print("4. Run Internet Speed Test")
        print("5. Exit")

        choice = input("Enter your selection:   ")

        if choice == "1":
            results = run_full_diagnostics()
            report_type = "full"
        elif choice == "2":
            results = run_system_diagnostics()
            report_type = "system"
        elif choice == "3":
            results = run_network_diagnostics()
            report_type = "network"
        elif choice == "4":
            results = check_speed()
            report_type = "speed"
        elif choice == "5":
            break
        else:
            print("Invalid selection. Please try again.")
            continue

        pprint(results, sort_dicts=False)
        prompt_save_report(results, report_type)

        input("\nPress Enter to return to the main menu....")


if __name__ == "__main__":
    main()
