import os
import json
import sys
from .colors import Colors

def get_config_path():
    home = os.path.expanduser("~")
    return os.path.join(home, ".shellsage_config.json")

def load_config():
    path = get_config_path()
    if os.path.exists(path):
        try:
            with open(path, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return None
    return None

def save_config(config_data):
    path = get_config_path()
    with open(path, "w") as f:
        json.dump(config_data, f, indent=4)

def setup_wizard():
    print(f"{Colors.BOLD}{Colors.PURPLE}Welcome to ShellSage Setup! \u2728{Colors.END}")
    print("To get started, please choose your preferred AI engine:\n")
    print(f"{Colors.CYAN}[1] Gemini (Cloud){Colors.END} - Fast, lightweight, highly accurate.")
    print(f"{Colors.CYAN}[2] Ollama (Local){Colors.END} - 100% Offline, runs locally (requires downloading a large model).")
    
    while True:
        choice = input("\nPlease choose 1 or 2: ").strip()
        if choice in ['1', '2']:
            break
        print(f"{Colors.RED}Invalid choice. Please type 1 or 2.{Colors.END}")
        
    if choice == '1':
        print(f"\n{Colors.PURPLE}You chose Gemini! 🚀{Colors.END}")
        print(f"{Colors.CYAN}1. Hold Ctrl and click this link to get your free API key:{Colors.END}")
        print(f"   {Colors.UNDERLINE}https://aistudio.google.com/app/apikey{Colors.END}")
        print(f"{Colors.CYAN}2. Sign in and click 'Create API key'.\n{Colors.END}")
        
        api_key = input(f"{Colors.YELLOW}Paste your API key here: {Colors.END}").strip()
        if not api_key:
            print(f"{Colors.RED}API key cannot be empty. Exiting.{Colors.END}")
            sys.exit(1)
            
        config = {"provider": "gemini", "api_key": api_key}
        save_config(config)
        print(f"\n{Colors.GREEN}✅ Success! Your Gemini API key has been securely saved.{Colors.END}")
        return config
        
    elif choice == '2':
        print(f"\n{Colors.PURPLE}You chose Ollama! 🦙{Colors.END}")
        from .installer import check_and_install_ollama
        check_and_install_ollama()
        
        config = {"provider": "ollama", "model": "llama3"}
        save_config(config)
        print(f"\n{Colors.GREEN}✅ Success! ShellSage is now fully offline.{Colors.END}")
        return config
