import sys
from .cli import parse_args
from .engine import generate_command
from .safety import analyze_command
from .executor import run_command
from .auth import load_config, setup_wizard
from .colors import Colors

def main():
    args = parse_args()
    
    if args.help or not args.instruction:
        print(f"{Colors.BOLD}{Colors.CYAN}ShellSage Usage:{Colors.END} shellsage \"<instruction>\"")
        print(f"\n{Colors.BOLD}Examples:{Colors.END}")
        print(f"  shellsage {Colors.YELLOW}\"find all pdf files larger than 10MB\"{Colors.END}")
        print(f"  shellsage {Colors.YELLOW}\"list all running processes\"{Colors.END}")
        sys.exit(0)
        
    config = load_config()
    if not config:
        config = setup_wizard()
        if not config:
            sys.exit(1)
            
    try:
        result = generate_command(args.instruction, config)
        command = result.get("command", "")
        explanation = result.get("explanation", "")
    except Exception as e:
        print(f"{Colors.RED}Error generating command: {e}{Colors.END}")
        sys.exit(1)
        
    warnings = analyze_command(command)
    
    print(f"\n{Colors.BOLD}{Colors.CYAN}Command:{Colors.END} {Colors.GREEN}{command}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}Explanation:{Colors.END} {explanation}")
    
    if warnings:
        print(f"\n{Colors.BOLD}{Colors.YELLOW}> [!WARNING] Dangerous operation detected:{Colors.END}")
        for w in warnings:
            print(f"  {Colors.RED}- {w}{Colors.END}")

    try:
        response = input(f"\n{Colors.BOLD}Do you want to run this?{Colors.END} [y/N]: ").strip().lower()
        if response in ('y', 'yes'):
            run_command(command)
        else:
            print(f"{Colors.BLUE}Cancelled execution.{Colors.END}")
            sys.exit(0)
    except KeyboardInterrupt:
        print(f"\n{Colors.BLUE}Cancelled.{Colors.END}")
        sys.exit(0)
