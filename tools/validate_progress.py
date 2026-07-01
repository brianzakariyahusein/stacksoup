import os
import re
import sys

def validate_progress(filepath):
    if not os.path.exists(filepath):
        print(f"Error: {filepath} not found.")
        sys.exit(1)

    with open(filepath, 'r') as f:
        lines = f.readlines()

    errors = []
    
    # Check header fields
    project_found = False
    type_found = False
    methodology_found = False
    
    for line in lines:
        if line.startswith('PROJECT:'):
            project_found = True
            value = line.split('PROJECT:')[1].strip()
            if not value or value == '[name]':
                errors.append("PROJECT field is empty or not filled out.")
        elif line.startswith('TYPE:'):
            type_found = True
            value = line.split('TYPE:')[1].strip()
            if not value or value == '[website / web app / software / etc]':
                errors.append("TYPE field is empty or not filled out.")
        elif line.startswith('METHODOLOGY:'):
            methodology_found = True
            value = line.split('METHODOLOGY:')[1].strip()
            if not value or value == '[filled after PROFILE]':
                # Valid if we haven't done PROFILE yet, but we'll allow it
                pass

    if not project_found:
        errors.append("PROJECT field not found.")
    if not type_found:
        errors.append("TYPE field not found.")
    if not methodology_found:
        errors.append("METHODOLOGY field not found.")

    # Check stages
    stages = [
        "PARSE", "INTAKE", "PROFILE", "BLUEPRINT", "ESTIMATE", 
        "ARCHITECT", "SCHEMA", "WIREFRAME", "STACKPICK", "SCAFFOLD", 
        "BUILD", "VALIDATE", "DEPLOY", "SUSTAIN", "DOCGEN"
    ]
    
    for i, line in enumerate(lines):
        match = re.match(r'^\[(.*?)\] (DONE|IN PROGRESS|PENDING)', line)
        if match:
            stage = match.group(1)
            status = match.group(2)
            if stage in stages and status == 'DONE':
                # Check next line for summary
                if i + 1 < len(lines) and lines[i+1].startswith('Summary:'):
                    summary = lines[i+1].split('Summary:')[1].strip()
                    if not summary or summary == '-' or summary == 'none':
                        errors.append(f"Stage {stage} is marked as DONE but the Summary is empty.")
                else:
                    errors.append(f"Stage {stage} is marked as DONE but there is no Summary line after it.")

    if errors:
        print("Validation failed. Found the following errors in PROGRESS.md:")
        for err in errors:
            print(f"- {err}")
        sys.exit(1)
    else:
        print("Validation successful! PROGRESS.md is formatted correctly.")

if __name__ == "__main__":
    path = ".stacksoup/PROGRESS.md"
    if not os.path.exists(path):
        path = "skill/PROGRESS.md"
    validate_progress(path)
