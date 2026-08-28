letters = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---', 
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-', 
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--', 
    'Z': '--..', ' ': '/',

    '1': '.----', '2': '..---', '3': '...--', '4': '....-', '5': '.....', 
    '6': '-....', '7': '--...', '8': '---..', '9': '----.', '0': '-----',
    
    ',': '--..--', '?': '..--..', '!': '-.-.--', "'": ".----.", '"': '.-..-.',  '-': '-....-',
}

# Reverse the dictionary for decoding
morse = {value: key for key, value in letters.items()}

# Added a loop to keep the program running until the user chooses to exit
while True:
    choice = input("\nType '1' for English to Morse code, '2' for Morse code to English, or '3' to exit: ")

    if choice == "1":
        english = input("Enter your words: ").upper()
        morse_code = []

        for i in english:
            # .get() returns None if the key isn't found, preventing crashes
            x = letters.get(i)
            if x:  # Only append if a valid translation was found
                morse_code.append(x)
                
        print("Result: " + " ".join(morse_code))

    elif choice == "2":
        # .strip() removes accidental spaces at the very beginning or end of the input
        morse_input = input("Enter Morse code: ").strip()
        
        # .split() with no arguments automatically handles multiple spaces safely 
        morse_list = morse_input.split() 
        
        english = []
        for i in morse_list:
            x = morse.get(i) # Safely attempt to find the character
            if x:
                english.append(x)
                
        print("Result: " + "".join(english))
        
    elif choice == "3":
        print("Exiting program. Goodbye!")
        break # This breaks the loop and ends the script
        
    else:
        print("Invalid choice. Please select 1, 2, or 3.")
