# IT Diagnostic Tool

![Version](https://img.shields.io/badge/Version-1.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.14-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-blue)
![Status](https://img.shields.io/badge/Status-Released-brightgreen)
![License](https://img.shields.io/badge/License-MIT-green)

A modular Python-based diagnostic tool designed to assist IT support and help desk technicians with identifying, troubleshooting, and documenting common computer and network issues.

## Development Status

Version 1.0.0 is the first public source-code release of IT Diagnostic Tool.

All planned functional tests, exception-handling tests, manual code reviews, automated linting checks, and final regression tests have been completed successfully.

## Features

### System Diagnostics

- Operating system identification
- Processor information
- Physical and logical CPU core counts
- CPU utilization measurement
- RAM capacity and utilization
- Windows disk capacity and utilization
- Isolated diagnostic error handling
- Consolidated system diagnostic results

### Network Diagnostics

- Computer hostname identification
- Local IP address retrieval
- Public IP address retrieval
- Internet connectivity testing
- DNS resolution testing
- TCP connection latency measurement
- Minimum, maximum, and average latency calculations
- Connection failure percentage calculation
- ICMP packet loss testing
- Structured error handling and diagnostic responses

### Internet Speed Testing

- Download speed measurement
- Upload speed measurement
- Speed test server selection
- Structured failure reporting
- Optional execution independent of standard diagnostics

### Diagnostic Reports

- Optional JSON report generation
- Timestamped filenames
- Separate report types for full, system, network, and speed diagnostics
- Automatic report directory creation
- Protection against overwriting existing reports
- JSON serialization validation
- Incomplete file cleanup when possible

## Requirements

### Tested Environment

- Windows 11
- Python 3.14.10
- Standard non-administrator execution

### Third-Party Dependencies

| Dependency | Version |
|---|---|
| psutil | 7.2.2 |
| requests | 2.34.2 |
| internetspeedtest | 1.0.1 |

Other operating systems and Python versions have not been formally tested.

## Installation

Clone the repository:

```bash
git clone https://github.com/TThroneburg/IT_Diagnostic_Tool.git
```

Navigate to the project directory:

```bash
cd IT_Diagnostic_Tool
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Launch the application:

```bash
python diagnostic_tool.py
```

## How to Use

After launching the application, the following interactive menu is displayed:

```text
===========================
IT DIAGNOSTICS TOOL V1.0
===========================
1. Run Full Diagnostics
2. Run System Diagnostics
3. Run Network Diagnostics
4. Run Internet Speed Test
5. Exit
```

| Option | Description |
|---|---|
| 1 | Runs system and network diagnostics |
| 2 | Runs system diagnostics only |
| 3 | Runs network diagnostics only |
| 4 | Performs an internet speed test |
| 5 | Exits the application |

Internet speed testing is excluded from full diagnostics and must be selected separately.

### Saving Diagnostic Reports

After completing a diagnostic operation, the application prompts the user:

```text
Would you like to save this diagnostic report? (Y/N):
```

- Enter `Y` to save the results as a JSON report.
- Enter `N` to continue without saving a report.

Reports are stored in a `reports` directory alongside the application.

Example filename:

```text
full_report_20270101_151713_822089.json
```

Saved reports can be reviewed locally or attached to compatible IT support tickets when permitted by organizational policy.

### Important Privacy Warning

**Version 1.0 does not automatically scrub or redact personally identifiable information (PII) or sensitive system and network information.**

Diagnostic reports may contain computer hostnames, IP addresses, hardware information, operating system details, and network configuration information.

Always review and redact sensitive information before sharing diagnostic results or attaching reports to support tickets.

## Privacy and Security

- Diagnostic reports are not automatically saved.
- Report creation requires explicit user confirmation.
- Generated reports are excluded from Git version control.
- The application does not automatically modify system settings or perform repairs.
- Network diagnostics communicate with external services to perform connectivity, public IP, DNS, latency, packet loss, and optional speed tests.

The application does not guarantee compliance with organizational security or data-handling policies. Users are responsible for obtaining authorization before running diagnostics on managed systems.

## Screenshots

### Main Menu

Interactive command-line interface providing access to all diagnostic operations.

![Main Menu](screenshots/main_menu.png)

### System Diagnostics

Displays operating system information, processor details, RAM utilization, and disk storage statistics.

![System Diagnostics](screenshots/system_diagnostics.png)

### Network Diagnostics

Displays network connectivity, IP information, DNS resolution, latency measurements, and packet loss statistics.

![Network Diagnostics](screenshots/network_diagnostics.png)

### Report Export

Demonstrates optional JSON report generation with timestamped filenames.

![Report Export](screenshots/report_export.png)

*Sensitive information has been redacted from screenshots where applicable.*

## Testing and Reliability

The application has undergone manual functional testing and simulated failure testing using Python's `unittest.mock` library.

Tested scenarios include:

- Normal system and network operation
- Disconnected internet connection
- Non-administrator execution
- Individual diagnostic failures
- Critically low available storage
- Completely full storage
- Partial and complete packet loss
- Unavailable and unreachable speed test servers
- Download and upload exceptions
- Invalid menu selections
- Invalid report-saving selections
- JSON serialization failures
- Simulated file permission errors
- Simulated partial file writes
- Report filename collisions

Individual system and network diagnostic failures are isolated to allow remaining diagnostics to continue whenever possible.

## Known Limitations

- Currently designed and tested for Windows.
- Storage diagnostics currently monitor the C: drive.
- Local IP retrieval may return a loopback address when disconnected.
- TCP connection latency is not equivalent to ICMP ping latency.
- External diagnostic services may be unavailable or restricted by network policies.
- Speed test measurements may vary or return zero.
- A failed upload test currently causes both speed measurements to be discarded.
- Diagnostic reports do not automatically redact sensitive information.
- Incomplete report cleanup may fail if filesystem permissions prevent deletion.
- Automated troubleshooting recommendations are not included in V1.0.

## Project Structure

```text
IT_Diagnostic_Tool/
├── diagnostic_tool.py
├── diagnostics/
│   ├── system.py
│   ├── network.py
│   ├── speed_test.py
│   └── utils.py
├── screenshots/
│   ├── main_menu.png
│   ├── system_diagnostics.png
│   ├── network_diagnostics.png
│   └── report_export.png
├── reports.py
├── reports/
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

The reports directory is generated when needed and excluded from version control.

## Technologies and Skills

- Python programming
- Socket programming
- HTTP requests
- Network troubleshooting
- System resource monitoring
- Hardware diagnostics
- Regular expressions
- Exception handling
- Type annotations
- Modular programming
- JSON serialization
- Filesystem management
- Unit testing techniques and mocking
- Git and GitHub

## Development Roadmap

### Version 1.1 — Usability Improvements

- Windows executable packaging
- Improved diagnostic output formatting
- Human-readable text report export

### Version 1.2 — Expanded Diagnostics

- Network interface identification
- Default gateway identification
- DNS server identification
- Improved local IP address identification
- Independent download and upload failure handling
- Optional sensitive information redaction
- Improved report-writing reliability
- Expanded automated testing

### Version 2.0 — Intelligent Troubleshooting

- Diagnostic result analysis
- Automated troubleshooting recommendations
- Identification of potential system and network issues
- Suggested troubleshooting steps

Future features and version assignments are subject to change.

## License

This project's original source code is licensed under the
MIT License. See the [LICENSE](LICENSE) file for details.

Third-party dependencies remain subject to their
respective licenses.

## Third-Party Dependencies

This project uses the following open-source libraries:

| Library | License |
|---|---|
| [psutil](https://github.com/giampaolo/psutil) | BSD-3-Clause |
| [requests](https://github.com/psf/requests) | Apache-2.0 |
| [internetspeedtest](https://github.com/internetspeedtest-net/internetspeedtest-py) | LGPL-3.0 |

Third-party libraries remain subject to their respective licenses.

## Project Goals

The goal of this project is to develop a practical IT support utility while strengthening my skills in Python programming, networking, troubleshooting, and software development.

This project is intended to demonstrate practical problem-solving, defensive programming, modular software architecture, and reliable diagnostic workflows.

## Feedback and Contributions

Feedback, bug reports, and feature suggestions are welcome through GitHub Issues.

Please remove sensitive system and network information from any diagnostic results submitted with an issue.

## Author

**Timothy Throneburg**

IT Student | U.S. Army Veteran | Aspiring IT Professional

[GitHub Profile](https://github.com/TThroneburg)