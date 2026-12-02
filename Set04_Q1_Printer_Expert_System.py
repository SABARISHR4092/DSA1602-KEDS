"""Set 4 - Q1: Home printer troubleshooting expert system."""
powered = input("Is the printer powered on? (yes/no): ").strip().lower()
connected = input("Is the printer connected to the computer by USB or Wi-Fi? (yes/no): ").strip().lower()
if powered not in ("yes","no") or connected not in ("yes","no"):
    print("Please answer only yes or no.")
elif powered == "no":
    print("Rule 1: Printer is off. Connect the power cable and switch it on.")
elif connected == "no":
    print("Rule 2: Connection missing. Check USB cable or reconnect printer to Wi-Fi.")
else:
    print("Rule 3: Power and connection are OK. Check paper, ink/toner, clear print queue, and restart printer.")
