import yaml
import subprocess
import logging
from pathlib import Path
from typing import List, Dict, Any
from mcp.server.fastmcp import FastMCP

# =====================================================
# Configuration
# =====================================================

BASE_DIR = Path(__file__).parent

# Load YAML configs
with open(BASE_DIR / "diagnostic.yaml", "r") as f:
    diagnostic_config = yaml.safe_load(f)

with open(BASE_DIR / "config.yaml", "r") as f:
    server_config = yaml.safe_load(f)

DEFAULT_USER = server_config.get("ssh_user", "admin")
ALLOWED_SERVERS = server_config["servers"]
ALLOWED_DIAGNOSTICS = list(diagnostic_config["diagnostics"].keys())

# Audit logging
logging.basicConfig(
    filename=BASE_DIR / "audit.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

mcp = FastMCP("Secure Infrastructure Diagnostic MCP")

# =====================================================
# Secure SSH Execution
# =====================================================

def run_ssh_command(host: str, command: str):

    ssh_command = [
        "ssh",
        "-n", # No stdin
        "-o", "StrictHostKeyChecking=yes",
        "-o", "BatchMode=yes",
        "-o", "ConnectTimeout=10",
        f"{DEFAULT_USER}@{host}",
        command
    ]

    try:
        result = subprocess.run(
            ssh_command,
            capture_output=True,
            text=True,
            timeout=60,
            stdin=subprocess.DEVNULL
        )

        return {
            "status": "success" if result.returncode == 0 else "non_zero_exit",
            "return_code": result.returncode,
            "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip()
        }

    except subprocess.TimeoutExpired as e:
        return {
            "status": "timeout",
            "stdout": e.stdout.strip() if e.stdout else "",
            "stderr": e.stderr.strip() if e.stderr else "Command timed out"
        }
# =====================================================
# MCP Tools
# =====================================================

@mcp.tool()
def list_servers() -> List[str]:
    return ALLOWED_SERVERS


@mcp.tool()
def list_diagnostics() -> List[str]:
    return ALLOWED_DIAGNOSTICS


@mcp.tool()
def run_diagnostic(hostname: str, diagnostic: str) -> Dict[str, Any]:

    # Validate host
    if hostname not in ALLOWED_SERVERS:
        return {"status": "error", "message": "Host not allowed."}

    # Validate diagnostic
    if diagnostic not in ALLOWED_DIAGNOSTICS:
        return {"status": "error", "message": "Diagnostic not allowed."}

    logging.info(f"Diagnostic run - Host: {hostname}, Type: {diagnostic}")

    commands = diagnostic_config["diagnostics"][diagnostic]["commands"]

    results = []

    for cmd in commands:

        if len(cmd) > 300:
            results.append({
                "command": cmd,
                "status": "error",
                "stderr": "Command too long"
            })
            continue

        execution_result = run_ssh_command(hostname, cmd)

        results.append({
            "command": cmd,
            "result": execution_result
        })

    return {
        "status": "completed",
        "hostname": hostname,
        "diagnostic": diagnostic,
        "results": results
    }

# =====================================================
# Start MCP
# =====================================================

if __name__ == "__main__":
    mcp.run()