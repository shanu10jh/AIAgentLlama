from groq import Groq
from dotenv import load_dotenv
import os
import subprocess

load_dotenv()

def clear_screen():
    # Use 'clear' for macOS/Linux (posix) and 'cls' for Windows
    command = 'clear' if os.name == 'posix' else 'cls'
    
    # Run the command through the shell
    subprocess.run(command, shell=True)

def main():
    #Clear the terminal screen before running the main function
    #clear_screen()

    # Initialize the Groq client with the API key from environment variables
    client = Groq(api_key = os.getenv("GROQ_API_KEY"))

    while True:
        user_input = input("You : ")
        if user_input.lower()=="exit":
            break
        
        # Create a chat completion request to the Groq API
        response = client.chat.completions.create(
            model = os.getenv("MODEL_NAME"),
            messages = [{"role": "user", "content": user_input}],
            temperature = 0.3
        )
        # Print the response from the Groq API
        print(f"AI: {response.choices[0].message.content}")

#This code acts as a safety guard that controls how your script executes. It ensures that the main() function only runs when you execute the file directly, but remains quiet if the file is imported as a module into another script
   
if __name__ == "__main__":
    main()