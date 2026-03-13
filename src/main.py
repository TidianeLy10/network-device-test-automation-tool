import subprocess

devices = ["8.8.8.8", "1.1.1.1"]

for device in devices:
    print(f"Testing connectivity to {device}...")
    
    result = subprocess.run(["ping", "-c", "3", device])
    
    if result.returncode == 0:
        print(f"{device} is reachable\n")
    else:
        print(f"{device} is unreachable\n")