import subprocess
import sys
import webbrowser
import time

def main():
    print("Starting apistudio...")
    proc = subprocess.Popen([sys.executable, "backend/server.py"])
    time.sleep(2)
    webbrowser.open("http://127.0.0.1:3141")
    try:
        proc.wait()
    except KeyboardInterrupt:
        proc.terminate()

if __name__ == "__main__":
    main()
