# Safe Diagnostic Commands

The following commands are considered read-only and safe for L1 investigation:

## System Resources
- `top -bn 1` (CPU and Memory)
- `free -h` (Memory)
- `df -h` (Disk Usage)
- `uptime` (System Load)

## Network
- `netstat -tuln` (Open Ports)
- `ss -tan` (Socket Statistics)
- `ping -c 4 <target>` (Network Connectivity)

## Logs
- `tail -n 100 <log_file>` (Last 100 lines)
- `grep "<pattern>" <log_file>` (Search logs)
- `journalctl -u <service> -n 50` (Service logs)

## Process/Service
- `ps aux` (Process list)
- `systemctl status <service>` (Service status)
