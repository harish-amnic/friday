import subprocess


def open_app(app_name: str):
    """Opens a Mac application by name."""
    try:
        subprocess.Popen(["open", "-a", app_name])
        print(f"Opened: {app_name}")
    except Exception as e:
        print(f"Failed to open {app_name}: {e}")


def close_app(app_name: str):
    """Quits a Mac application by name."""
    try:
        subprocess.run(["osascript", "-e", f'quit app "{app_name}"'])
        print(f"Closed: {app_name}")
    except Exception as e:
        print(f"Failed to close {app_name}: {e}")


def web_search(query: str):
    """Opens a Google search in the default browser."""
    import urllib.parse
    url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
    subprocess.Popen(["open", url])
    print(f"Searching for: {query}")


def execute(action: dict):
    """Executes the action returned by the AI brain."""
    action_type = action.get("action")

    if action_type == "open_apps":
        for app in action.get("apps", []):
            open_app(app)

    elif action_type == "close_app":
        for app in action.get("apps", []):
            close_app(app)

    elif action_type == "web_search":
        web_search(action.get("query", ""))

    elif action_type == "unknown":
        print("No action taken — command not understood.")

    else:
        print(f"Unknown action type: {action_type}")
