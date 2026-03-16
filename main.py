import os

from sqlalchemy import create_engine
from dotenv import load_dotenv
load_dotenv()
engine = create_engine(os.getenv("AIVEN_MYSQL_REPODROP_AUTH_SERVICES"), echo=True)



print(engine)
# def main():
#     print("Hello from repodrop-auth-server!")
#
#
# if __name__ == "__main__":
#     main()
