import subprocess
from datetime import datetime


def log(msg: str):
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}")


def open_app(app_name: str):
    result = subprocess.run(["open", "-a", app_name], capture_output=True, text=True)
    if result.returncode == 0:
        log(f"Opened: {app_name}")
    else:
        log(f"Failed to open {app_name}: {result.stderr.strip()}")
        from speaker import speak
        speak(f"I couldn't find {app_name}. Is it installed?")


def close_app(app_name: str):
    subprocess.run(["osascript", "-e", f'quit app "{app_name}"'])
    log(f"Closed: {app_name}")


def web_search(query: str):
    import urllib.parse
    url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
    subprocess.Popen(["open", url])
    log(f"Web search: {query}")


def execute(action: dict):
    action_type = action.get("action")
    log(f"Action: {action_type} | {action}")

    if action_type in ("open_apps", "open_app"):
        for app in action.get("apps", []):
            open_app(app)

    elif action_type == "close_app":
        for app in action.get("apps", []):
            close_app(app)

    elif action_type == "web_search":
        web_search(action.get("query", ""))

    elif action_type == "unknown":
        log("No action taken — command not understood.")

    else:
        log(f"Unknown action type: {action_type}")
