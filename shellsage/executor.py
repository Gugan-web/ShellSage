import subprocess
import sys
from .colors import Colors

def run_command(command: str):
    """
    Executes the command string using subprocess.
    Directly streams standard output and standard error to the user's terminal.
    """
    try:
        print(f"{Colors.CYAN}> Executing:{Colors.END} {Colors.GREEN}{command}{Colors.END}\n", flush=True)
        # We need shell=True to execute standard bash pipelines/redirects.
        # This is exactly what the user is asking the model to build.
        result = subprocess.run(command, shell=True)
        sys.exit(result.returncode)
        
    except KeyboardInterrupt:
        print(f"\n{Colors.RED}> Execution interrupted by user.{Colors.END}")
        sys.exit(130)
