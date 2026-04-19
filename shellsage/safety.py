import re

DESTRUCTIVE_COMMANDS = {
    "rm": "Removes files or directories. Verify paths carefully.",
    "mkfs": "Formats a filesystem, which irreversibly destroys data.",
    "dd": "Raw data copying tool. Can overwrite disks if of/if are mixed up.",
    ">": "Redirection rewrites a file completely.",
    "mv": "Moving files can overwrite existing files without prompting.",
    "wget": "Can download potentially malicious payloads.",
    "curl": "Can fetch potentially malicious scripts."
}

def analyze_command(command: str) -> list:
    """
    Returns a list of warnings if potentially destructive patterns are found.
    """
    warnings = []
    
    # Tokenize loosely to find base commands
    # This is a naive parser but acts as a basic safety net.
    tokens = re.split(r'\s+|;|\||&', command)
    
    for token in tokens:
        if not token:
            continue
        # Strip path from command if any (e.g., /usr/bin/rm -> rm)
        base_cmd = token.split('/')[-1]
        
        if base_cmd in DESTRUCTIVE_COMMANDS:
             warnings.append(f"Contains '{base_cmd}': {DESTRUCTIVE_COMMANDS[base_cmd]}")
             
    # Special exact-match extremely dangerous checks
    if "rm -rf /" in command or "rm -fr /" in command:
        warnings.append("EXTREME DANGER: Attempts to delete root or global paths recursively.")
        
    return warnings
