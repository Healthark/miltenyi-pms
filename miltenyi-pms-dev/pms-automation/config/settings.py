import os
from dotenv import load_dotenv

load_dotenv(".env.test")

BASE_URL = os.environ["BASE_URL"]
API_URL = os.environ["API_URL"]

USERS = {
    "admin":   (os.environ["ADMIN_EMAIL"],   os.environ["ADMIN_PASSWORD"]),
    "mentor":  (os.environ["MENTOR_EMAIL"],  os.environ["MENTOR_PASSWORD"]),
    "mentor2": (os.environ["MENTOR2_EMAIL"], os.environ["MENTOR2_PASSWORD"]),
    "staff":   (os.environ["STAFF_EMAIL"],   os.environ["STAFF_PASSWORD"]),
}