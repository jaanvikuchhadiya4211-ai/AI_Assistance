import os
import webbrowser
import datetime


def assistant():
    print("Hi! I am your simple assistant.")
    
    while True:
        command = input("\nEnter command: ").lower()
        
        if "open chrome" in command:
            print("Opening Chrome...")
            os.system("start chrome")

        # elif "open instagram" in command:
        #     print("opening instagram...")
        #     os.system("start instagram")

        elif "open notepad" in command:
            print("Opening Notepad...")
            os.system("start notepad")
            
        elif "time" in command:
            current_time = datetime.datetime.now().strftime("%H:%M")
            print("Current time:", current_time)
        
        elif "search for" in command:
            query = command.replace("search for", "")
            print(f"Searching for {query}...")
            webbrowser.open("https://www.google.com/search?q=" + query)
        
        elif "exit" in command or "bye" in command:
            print("Goodbye!")
            break
        
        else:
            print("Command not recognized. Try again.")

# Run the assistant
assistant()
