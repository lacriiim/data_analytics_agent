import os


def generate_file_report(output_filename="file_report.txt"):
    """
    Generates a text file containing the path and content of every file
    in the current directory and its subdirectories.
    """
    # Exclude common directories and the output file itself
    exclude_dirs = ['.git', '.idea', 'venv', '__pycache__']
    exclude_files = [output_filename, os.path.basename(__file__)]

    with open(output_filename, 'w', encoding='utf-8') as report_file:
        for root, dirs, files in os.walk('.'):
            # Filter out excluded directories
            dirs[:] = [d for d in dirs if d not in exclude_dirs]

            for filename in files:
                if filename in exclude_files:
                    continue

                filepath = os.path.join(root, filename)

                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()

                    report_file.write(f"--- {filepath} ---")
                    report_file.write(content)
                    report_file.write("\n\n")

                except (UnicodeDecodeError, IOError) as e:
                    # Skip files that can't be read as text or have other issues
                    report_file.write(f"--- {filepath} ---")
                    report_file.write(f"Could not read file: {e}\n\n")


if __name__ == "__main__":
    generate_file_report()
    print("File report generated successfully.")