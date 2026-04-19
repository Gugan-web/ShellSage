import sys
import os
import urllib.request
import subprocess
import tempfile
import time
from .colors import Colors

def is_ollama_running():
    try:
        req = urllib.request.Request("http://localhost:11434/")
        with urllib.request.urlopen(req, timeout=2) as response:
            return response.status == 200
    except Exception:
        return False

def pull_llama3():
    print(f"{Colors.BLUE}> Pulling the 'llama3' model. This may take a few minutes...{Colors.END}")
    try:
        subprocess.run(["ollama", "pull", "llama3"], check=True)
        print(f"{Colors.GREEN}✅ llama3 is ready to use offline!{Colors.END}")
    except subprocess.CalledProcessError:
        print(f"{Colors.YELLOW}> [!WARNING] Failed to pull llama3 automatically. You may need to run 'ollama pull llama3' manually.{Colors.END}")

def check_and_install_ollama():
    if is_ollama_running():
        return True

    # Try to see if it's installed but not running
    try:
        subprocess.run(["ollama", "--version"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        print(f"{Colors.BLUE}> Ollama is installed but not running. Trying to start it...{Colors.END}")
        # Since starting Ollama requires a background service, we just advise the user.
        print(f"{Colors.BLUE}> Please start the Ollama application from your Start menu, then try again.{Colors.END}")
        sys.exit(1)
    except FileNotFoundError:
        pass # Not installed

    if sys.platform != "win32":
        print(f"{Colors.RED}> Ollama is not installed. Please install it from https://ollama.com/download{Colors.END}")
        sys.exit(1)
        
    print(f"\n{Colors.RED}Ollama (Local AI Engine) was not found on your system.{Colors.END}")
    print(f"{Colors.CYAN}ShellSage can automatically download and initiate the official Ollama installer for you.{Colors.END}")
    
    choice = input(f"\n{Colors.BOLD}Do you want to download and install Ollama now?{Colors.END} [y/N]: ").strip().lower()
    if choice not in ('y', 'yes'):
        print(f"{Colors.YELLOW}Installation cancelled. Please choose Gemini instead or install Ollama manually.{Colors.END}")
        sys.exit(1)
        
    print(f"{Colors.BLUE}> Downloading OllamaSetup.exe (this will take a moment)...{Colors.END}")
    download_url = "https://ollama.com/download/OllamaSetup.exe"
    
    temp_dir = tempfile.gettempdir()
    installer_path = os.path.join(temp_dir, "OllamaSetup.exe")
    
    try:
        urllib.request.urlretrieve(download_url, installer_path)
    except Exception as e:
        print(f"{Colors.RED}> Error downloading Ollama: {e}{Colors.END}")
        sys.exit(1)
        
    print(f"\n{Colors.BLUE}> Launching installer... Please follow the installation wizard on your screen.{Colors.END}")
    print(f"{Colors.CYAN}> Note: Once the installation finishes, you may need to restart your terminal.{Colors.END}")
    
    try:
        subprocess.run([installer_path], check=True)
    except subprocess.CalledProcessError:
        print(f"{Colors.RED}> Installation was cancelled or failed.{Colors.END}")
        sys.exit(1)
        
    print(f"{Colors.BLUE}> Waiting for Ollama engine to boot up...{Colors.END}")
    for _ in range(15):
        if is_ollama_running():
            break
        time.sleep(2)
        
    if not is_ollama_running():
        print(f"\n{Colors.RED}> [!WARNING] ShellSage couldn't detect Ollama running. Please start it manually and re-run ShellSage.{Colors.END}")
        sys.exit(1)
        
    pull_llama3()
