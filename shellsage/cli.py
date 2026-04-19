import argparse

def parse_args():
    parser = argparse.ArgumentParser(
        description="ShellSage: Translate plain English into exact shell commands.",
        add_help=False
    )
    # Custom help to keep it minimal
    parser.add_argument("instruction", type=str, nargs="?", help="Plain English instruction")
    parser.add_argument("-h", "--help", action="store_true", help="Show this message and exit")
    
    # We keep --run silently accepted for programmatic backward compatibility,
    # but it is intentionally hidden from help output.
    parser.add_argument("--run", action="store_true", help=argparse.SUPPRESS)
    
    return parser.parse_args()
