import subprocess
import time

cmd = [
    "ssh",
    "-o", "StrictHostKeyChecking=yes",
    "-o", "BatchMode=yes",
    "-o", "ConnectTimeout=10",
    "paul@192.168.1.44",
    'smartctl -a /dev/sda'
]

print("Starting subprocess.run...")
start = time.time()
try:
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        timeout=10,
        stdin=subprocess.DEVNULL # Add this
    )
    print(f"Finished in {time.time() - start:.2f}s with returncode {result.returncode}")
    print(f"Stdout: {result.stdout.strip()}")
    print(f"Stderr: {result.stderr.strip()}")
except subprocess.TimeoutExpired as e:
    print(f"Timed out after {time.time() - start:.2f}s")
    print(f"Stdout so far: {e.stdout.strip() if e.stdout else 'None'}")
    print(f"Stderr so far: {e.stderr.strip() if e.stderr else 'None'}")
