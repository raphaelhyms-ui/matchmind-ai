
from datetime import datetime

APP_NAME = "MatchMind AI"
VERSION = "1.0.0"

SPORTS = [
    "Football",
    "Basketball",
    "Tennis",
    "Volleyball",
    "Baseball"
]

def welcome():
    print("=" * 40)
    print(APP_NAME)
    print("Sports Intelligence Platform")
    print("=" * 40)
    print("Sports disponibles :")
    for sport in SPORTS:
        print("-", sport)
    print("System status: INITIALIZED")
    print("Date:", datetime.now())

if __name__ == "__main__":
    welcome()
    
