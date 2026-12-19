"""Desktop launcher for the local Bluetooth route panel."""
import sys
import threading
import time
import webbrowser
import socket
from start import panel_running

URL = "http://127.0.0.1:8000"

def open_ready():
    for _ in range(180):
        if panel_running(URL):
            webbrowser.open(URL)
            return
        time.sleep(0.5)
    print("Still starting. Open", URL, "when ready.")

def launch():
    if panel_running(URL):
        webbrowser.open(URL)
        return
    with socket.socket() as s:
        if s.connect_ex(("127.0.0.1",8000)) == 0:
            raise RuntimeError("Another program is using port 8000. Close it and try again.")
    import web_ui
    print("MiniBot Auto | Leave this window open. Press Ctrl+C to close the panel.")
    print("Choose the outgoing MiniBot-Control port in the browser.")
    threading.Thread(target=open_ready, daemon=True).start()
    web_ui.main()

if __name__ == "__main__":
    try:
        launch()
    except Exception:
        import traceback
        traceback.print_exc()
        input("Press Enter to exit.")
