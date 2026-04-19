import os
import json
import urllib.request
import urllib.error
import platform

GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"
OLLAMA_API_URL = "http://localhost:11434/api/generate"

def get_os_hint():
    current_os = platform.system()
    if current_os == "Windows":
        return (
            "You are generating commands for a Windows system. "
            "Use PowerShell commands (or cmd if simpler). "
            "IMPORTANT: If you use PowerShell, prefix it as `powershell -c \"...\"` "
            "so it safely executes under cmd.exe, UNLESS the tool is a standard Windows cmd tool."
        )
    elif current_os == "Darwin":
        return "You are generating commands for macOS via zsh/bash."
    return "You are generating commands for a Linux/Unix bash shell."

def call_gemini(instruction: str, api_key: str) -> dict:
    url = f"{GEMINI_API_URL}?key={api_key}"
    system_instruction = (
        f"You are an expert transcriber. {get_os_hint()} "
        "You must translate the user's natural language instruction into a single, valid command line snippet. "
        "You must also provide a short, plain English 1-sentence explanation of what the command does. "
        "You must output ONLY valid JSON in the exact structure: "
        "{\"command\": \"the command string\", \"explanation\": \"short explanation\"}."
    )
    
    data = {
        "system_instruction": {
            "parts": [{"text": system_instruction}]
        },
        "contents": [
            {"parts": [{"text": instruction}]}
        ],
        "generationConfig": {
            "temperature": 0.0,
            "maxOutputTokens": 2048,
            "responseMimeType": "application/json",
        }
    }
    
    req = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode("utf-8"))
            
            try:
                text = result["candidates"][0]["content"]["parts"][0]["text"].strip()
                import re
                match = re.search(r'\{.*\}', text, re.DOTALL)
                if match:
                    json_str = match.group(0)
                    return json.loads(json_str)
                else:
                    return json.loads(text)
            except (KeyError, IndexError, json.JSONDecodeError):
                raise ValueError(f"Unexpected response format from Gemini API:\n{result}")
    except urllib.error.HTTPError as e:
        error_msg = e.read().decode("utf-8")
        raise RuntimeError(f"API Error ({e.code}): {error_msg}")

def call_ollama(instruction: str, model: str) -> dict:
    prompt = (
        f"You are an expert transcriber. {get_os_hint()}\n"
        "You must translate the user's natural language instruction into a single, valid command line snippet.\n"
        "You must also provide a short, plain English 1-sentence explanation of what the command does.\n"
        "You must output ONLY valid JSON in the exact structure:\n"
        "{\"command\": \"the command string\", \"explanation\": \"short explanation\"}.\n\n"
        f"User Instruction: {instruction}"
    )
    
    data = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "format": "json"
    }
    
    req = urllib.request.Request(
        OLLAMA_API_URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode("utf-8"))
            text = result.get("response", "").strip()
            
            import re
            match = re.search(r'\{.*\}', text, re.DOTALL)
            if match:
                json_str = match.group(0)
                return json.loads(json_str)
            else:
                return json.loads(text)
    except Exception as e:
        raise RuntimeError(f"Error communicating with Ollama: {e}\nEnsure Ollama is running and the model {model} is installed.")

def generate_command(instruction: str, config: dict) -> dict:
    provider = config.get("provider", "gemini")
    
    if provider == "ollama":
        model = config.get("model", "llama3")
        return call_ollama(instruction, model)
    else:
        # Check env first as override, then config
        api_key = os.getenv("GEMINI_API_KEY") or config.get("api_key")
        if not api_key:
             raise ValueError("GEMINI_API_KEY environment variable is not set. Please set it or run the setup wizard.")
        return call_gemini(instruction, api_key)
