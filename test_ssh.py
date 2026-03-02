import subprocess

cmd = [
    "ssh",
    "paul@192.168.1.44",
    "df -h"
]

result = subprocess.run(
    cmd,
    capture_output=True,
    text=True,
    timeout=20
)

print("STDOUT:\n", result.stdout)
print("STDERR:\n", result.stderr)