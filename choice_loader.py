# STAND IN for a teammate's Role 1 file. Replace it with the real choice_loader.py when it is ready.
import sys


# Read choices.txt and return a dictionary of choice names and descriptions.
def load_choices(file_path):
    choice_details = {}

    try:
        choices_file = open(file_path, "r")
    except FileNotFoundError:
        print("Could not find the file " + file_path + ". Check the name and the folder.")
        sys.exit()

    line_number = 0
    for line in choices_file:
        line_number = line_number + 1
        line = line.strip()

        # Skip blank lines.
        if line == "":
            continue

        # Each line needs a name, a bar and a description.
        if "|" not in line:
            print("Warning: line " + str(line_number) + " has no bar, so it was skipped.")
            continue

        parts = line.split("|", 1)
        name = parts[0].strip()
        description = parts[1].strip()

        if name == "" or description == "":
            print("Warning: line " + str(line_number) + " is missing a name or a description, so it was skipped.")
            continue

        choice_details[name] = description

    choices_file.close()
    return choice_details
