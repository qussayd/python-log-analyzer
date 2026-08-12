import sys


def analyze_log(filename):
    info_count = 0
    warning_count = 0
    error_count = 0
    errors = {}

    try:
        with open(filename, "r") as file:
            for line in file:
                if "INFO" in line:
                    info_count += 1

                elif "WARNING" in line:
                    warning_count += 1

                elif "ERROR" in line:
                    error_count += 1

                    error_message = line.split("ERROR", 1)[1].strip()

                    if error_message in errors:
                        errors[error_message] += 1
                    else:
                        errors[error_message] = 1

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)

    return info_count, warning_count, error_count, errors


if len(sys.argv) != 2:
    print("Usage: python3 log_analyzer.py <logfile>")
    sys.exit(1)


filename = sys.argv[1]

info, warning, error, errors = analyze_log(filename)

print("===== LOG ANALYSIS =====")
print(f"INFO: {info}")
print(f"WARNING: {warning}")
print(f"ERROR: {error}")

print("\n===== TOP ERRORS =====")

for message, count in errors.items():
    print(f"{message}: {count}")
