# Infrastructure Diagnostic MCP Server

This tool provides a Model Context Protocol (MCP) server for running diagnostic commands on remote infrastructure via SSH.

## Prerequisites

- **Python 3.10+**
- **SSH Client:** Configured with key-based authentication (passwordless) to the target servers.
- **MCP Host:** A compatible MCP host (e.g., Claude Desktop, Gemini CLI).

## Installation

1.  **Clone the Repository:**
    ```bash
    git clone <repository_url>
    cd diag-auto
    ```

2.  **Create a Virtual Environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install mcp pyyaml
    ```

## Configuration

1.  **Server List:**
    Create a `config.yaml` file from the example:
    ```bash
    cp config.yaml.example config.yaml
    ```
    Edit `config.yaml` and set your `ssh_user` and the list of `servers` you want to manage.

2.  **Diagnostics:**
    Review `diagnostic.yaml` to see or add available diagnostic commands.

## Running the Server

To start the MCP server manually:
```bash
python server.py
```

## Adding the custom MCP to gemini cli client

Add the following to your gemini cli `settgins.json`: usually located in C:\Users\<profile>\.gemini\settings.json

```json
{
  "mcpServers": {
    "readonly-ssh-tool": {
      "command": "~samaple ath/diag-auto/venv/Scripts/python.exe",
      "args": [
        "~sample path/diag-auto/server.py"
      ]
    }
  }
}
```

## Security Notes

- The server uses SSH BatchMode and requires pre-configured SSH keys.
- Ensure the `ssh_user` has appropriate (and minimal) permissions on the target servers.
- Audit logs are stored in `audit.log`.
