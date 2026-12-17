import os, sys
settings = {"mode": "test", "region": os.environ.get("REGION", "us-central1")}
print("mode:", settings["mode"])
print("region:", settings["region"])
sys.exit(0)
