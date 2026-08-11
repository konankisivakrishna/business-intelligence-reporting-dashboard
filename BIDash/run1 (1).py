import subprocess
import sys
import os
import webbrowser
import time


def main():

    base_dir = os.path.dirname(os.path.abspath(__file__))
    app_path = os.path.join(base_dir, "app.py")

    print("================================")
    print("Starting BI Dashboard")
    print("================================")
    print("Python:", sys.executable)
    print("App:", app_path)

    if not os.path.exists(app_path):
        print("ERROR: app.py not found!")
        input("Press Enter to exit...")
        return

    log_file = os.path.join(base_dir, "streamlit.log")

    with open(log_file, "w", encoding="utf-8") as log:

        process = subprocess.Popen(
            [
                sys.executable,
                "-m",
                "streamlit",
                "run",
                app_path,
                "--server.port=8501",
                "--server.headless=true"
            ],
            cwd=base_dir,
            stdout=log,
            stderr=log
        )

    print("Streamlit process started.")
    print("Process ID:", process.pid)

    time.sleep(5)

    if process.poll() is not None:
        print("\nStreamlit stopped!")
        print("Check this file:")
        print(log_file)

        with open(log_file, "r", encoding="utf-8") as f:
            print("\n========== ERROR ==========")
            print(f.read())

        input("\nPress Enter to exit...")
        return

    print("\nStreamlit is running!")
    print("Opening browser...")
    print("http://localhost:8501")

    webbrowser.open("http://localhost:8501")


if __name__ == "__main__":
    main()
