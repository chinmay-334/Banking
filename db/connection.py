import psycopg2
import yaml

def get_connection():
    with open("config/config.yml") as f:
        config = yaml.safe_load(f)

    db = config["database"]

    print("Connecting to DB:", db["db"])  # remove later

    conn = psycopg2.connect(
        host=db["host"],
        port=db["port"],
        user=db["user"],
        password=db["password"],
        dbname=db["db"].strip()
    )

    return conn