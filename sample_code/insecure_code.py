import subprocess

def run_command(command):
    # Demonstration only: shell=True with untrusted input is unsafe.
    return subprocess.run(command, shell=True, capture_output=True, text=True)
