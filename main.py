import platform
import signal
import sys
import time

VERSION = "1.0.1"
running = True

def stop(signum, frame):
    global running
    running = False

def main():
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    print(f"OVERWATCH HOSTING DIAGNOSTIC: {VERSION}", flush=True)
    print(f"Python: {platform.python_version()}", flush=True)
    print(f"Platform: {platform.system()} {platform.machine()}", flush=True)
    import discord
    import openai
    import dotenv
    print(f"Discord SDK: PASS {discord.__version__}", flush=True)
    print(f"OpenAI SDK: PASS {openai.__version__}", flush=True)
    print("Dotenv: PASS", flush=True)
    print("Credential-free deployment test; no external API calls", flush=True)
    started = time.monotonic()
    next_heartbeat = started
    while running:
        now = time.monotonic()
        if now >= next_heartbeat:
            print(f"HEARTBEAT: uptime={int(now-started)}s", flush=True)
            next_heartbeat = now + 30
        time.sleep(0.2)
    print("OVERWATCH DIAGNOSTIC: STOPPED", flush=True)

if __name__ == "__main__":
    main()
