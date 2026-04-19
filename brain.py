import json
import urllib.request

SYSTEM_PROMPT = """
You are Friday, a smart Mac desktop assistant.
The user will give you a voice command. Your job is to understand it and return a structured JSON response.

Return ONLY valid JSON in this format:
{
  "action": "open_apps" | "close_app" | "web_search" | "reminder" | "unknown",
  "apps": ["AppName1", "AppName2"],   // for open_apps/close_app
  "query": "search term",              // for web_search
  "message": "reminder text",          // for reminder
  "response": "What Friday says back to the user"
}

App name mappings (use exact Mac app names):
- "chrome" or "browser" → "Google Chrome"
- "intellij" → "IntelliJ IDEA"
- "terminal" → "Terminal"
- "vscode" or "vs code" or "code" → "Visual Studio Code"
- "slack" → "Slack"
- "spotify" → "Spotify"
- "finder" → "Finder"
- "notes" → "Notes"
- "calendar" → "Calendar"

Examples:
User: "open chrome and intellij"
Response: {"action": "open_apps", "apps": ["Google Chrome", "IntelliJ IDEA"], "response": "Opening Chrome and IntelliJ for you!"}

User: "open spotify"
Response: {"action": "open_apps", "apps": ["Spotify"], "response": "Sure, opening Spotify!"}
"""


def understand_command(text: str) -> dict:
    """Sends user command to local Ollama and returns parsed action dict."""
    prompt = f"{SYSTEM_PROMPT}\n\nUser command: {text}\n\nRespond with ONLY valid JSON:"

    payload = json.dumps({
        "model": "llama3",
        "prompt": prompt,
        "stream": True
    }).encode("utf-8")

    req = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"}
    )

    try:
        raw = ""
        with urllib.request.urlopen(req, timeout=30) as res:
            for line in res:
                chunk = json.loads(line.decode("utf-8"))
                raw += chunk.get("response", "")
                if chunk.get("done"):
                    break
        raw = raw.strip()
        # Extract JSON if wrapped in markdown code block
        if "```" in raw:
            raw = raw.split("```")[1].replace("json", "").strip()
        return json.loads(raw)
    except Exception as e:
        print(f"Brain error: {e}")
        return {
            "action": "unknown",
            "response": "Sorry, I didn't quite understand that. Could you repeat?"
        }
