import subprocess

import subprocess

# Run the 'ls -aF' command
subprocess.run(["ls", "-aF"])

# Run the 'echo "hello world"' command
subprocess.run(["echo", "hello world"])

# Run the 'date +%Y%m%d' command
subprocess.run(["date", "+%Y%m%d"])

# Run 'wc -l sagittal_brain.py' command
subprocess.run(["wc", "-l", "sagittal_brain.py"])

# Run 'wc -c AFileThatDoesNot.exist' command
subprocess.run(["wc", "-c", "AFileThatDoesNot.exist"])

# Call Charlene's Python script
result = subprocess.run(["python3", "sagittal_brain.py"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)

# Capture and print the output
print("Output:", result.stdout.decode())  # Print the output from the script
print("Errors:", result.stderr.decode())  # Print any errors
