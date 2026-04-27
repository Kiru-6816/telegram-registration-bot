import os
from dotenv import load_dotenv

load_dotenv()

# Token
TOKEN = os.getenv("TOKEN")

# Database credentials
HOST = os.getenv("HOST")
USER = os.getenv("USER")
PASSWORD = os.getenv("PASSWORD")
NAME = os.getenv("NAME")
ADMIN = os.getenv("ADMIN")

if ADMIN:
    ADMIN = list(map(int, os.getenv("ADMIN", "").split(",")))
else:
    ADMIN = []
