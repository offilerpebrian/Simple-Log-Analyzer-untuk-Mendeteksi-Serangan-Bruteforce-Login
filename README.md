# Bruteforce Detector

This is a mini cybersecurity project that scans server logs and detects possible bruteforce login attempts based on failed SSH login attempts.

## Features
- Parses `auth.log` file
- Detects IPs with multiple failed login attempts
- Outputs suspicious IPs to a file

## Usage
```bash
python log_analyzer.py
```

## Example Output
```
IP mencurigakan:
192.168.1.100 -> 3 attempts
103.145.12.1 -> 5 attempts
```

## Folder Structure
```
bruteforce-detector/
├── log_analyzer.py
├── sample_log/
│   └── auth.log
├── output/
│   └── suspected_ips.txt (generated after running)
```

> ⚠️ For educational use only. Do not use on unauthorized systems.