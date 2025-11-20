import os

API_ID    = os.environ.get("36925285", "")
API_HASH  = os.environ.get("ef3e2c581370c93287854dc36d78c13c", "")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "") 

WEBHOOK = True  # Don't change this
PORT = int(os.environ.get("PORT", 8870))  # Default to 8000 if not set
