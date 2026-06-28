from datetime import datetime
def log_event(message):
    with open("data/logs/system.log","a") as f:
        timestamp = datetime.now().strftime("%y-%m-%d %H:%M:%S")
        f.write(f"{timestamp}-{message}\n")