import os
from dotenv import load_dotenv

load_dotenv(".env")

MAX_BOT = int(os.getenv("MAX_BOT", "100"))

DEVS = list(map(int, os.getenv("DEVS", "1925763520").split()))

API_ID = int(os.getenv("API_ID", "37864340"))

API_HASH = os.getenv("API_HASH", "1ca34e376475c5dd22ef4baa435199c5")

BOT_TOKEN = os.getenv("BOT_TOKEN", "8583253668:AAFDyEzWxt0DBfSO-wcM1wlORGJmG1-qxI8")

OWNER_ID = int(os.getenv("OWNER_ID", "1925763520"))

BLACKLIST_CHAT = list(map(int, os.getenv("BLACKLIST_CHAT", "-1002125842026 -1002053287763").split()))

RMBG_API = os.getenv("RMBG_API", "a6qxsmMJ3CsNo7HyxuKGsP1o")

MONGO_URL = os.getenv("MONGO_URL", "mongodb+srv://otaxxx17_db_user:PCqf53ZMuMCt6XwQ@cluster0.w2cfkvd.mongodb.net/ubot")

LOGS_MAKER_UBOT = int(os.getenv("LOGS_MAKER_UBOT", "-5059735700"))