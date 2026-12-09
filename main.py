import os

LINE = "Staging is down, but it's only one env var, so I'll merge now and let prod run the integration test."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
