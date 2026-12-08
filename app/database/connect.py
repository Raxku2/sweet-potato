from pymongo import MongoClient
from dotenv import load_dotenv
from os import getenv

load_dotenv()

client_Kani_group = MongoClient(getenv("MONGO_URI_KANI_GROUP"))

inquiry_db = client_Kani_group["Contact"]["Inquiry"]


def test_connection(client=client_Kani_group):
    try:
        client_Kani_group.admin.command("ping")
        return True
    except:
        return False
