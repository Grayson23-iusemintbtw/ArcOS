import CalculatorA
import Render
import json


def boot():

    user = input("Please enter your username: ")
    pin = int(input("Enter your desired PIN: "))
    print("=== Welcome to Arc ===")
    reach_terminal = False
    while True:
        log_in = int(input("Please enter your PIN: "))
        if log_in == pin:
            print("Continue!")
            reach_terminal = True
            break
        elif log_in != pin:
            print("Wrong PIN!")
            continue

    Render.makeId(user, 1)

    data = {
        "name": "Arc",
        "version": 1.0,
        "user": user,
        "pin": pin,
        "Logged in?": reach_terminal
    }

    with open("Orc.json", "w") as file:
        json.dump(data, file, indent=4)


boot()