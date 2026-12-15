import sys
config = {"port": 8080, "database_url": "postgres://localhost:5432/orders"}
print("starting server on port", config["port"])
print("database url:", config.get("database_url"))
sys.exit(0)
