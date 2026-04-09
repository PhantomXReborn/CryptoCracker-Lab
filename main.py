#!/usr/bin/env python3
"""
CryptoCracker Lab - Waterloo Style Cryptography Project
Learn encryption, decryption, and brute force attacks with Caesar cipher.
"""

import string
import time

# ==================== MISSING SEGMENT 1 ====================
def caesar_encrypt(text, shift):
    """
    Encrypt text using Caesar cipher (shift letters by given amount)
    Keep spaces and punctuation unchanged
    """
    result = ""
    
    # MISSING: Loop through each character in text
    # MISSING: Check if character is uppercase letter (A-Z)
    # MISSING: Check if character is lowercase letter (a-z)
    # MISSING: Shift using: chr((ord(char) - base + shift) % 26 + base)
    # MISSING: Keep non-letters unchanged
    # YOUR CODE HERE (8-10 lines)
    
    return result

# ==================== MISSING SEGMENT 2 ====================
def caesar_decrypt(text, shift):
    """
    Decrypt text by shifting backwards
    Hint: Decryption is just encryption with negative shift
    """
    # MISSING: Call caesar_encrypt with negative shift
    # YOUR CODE HERE (1 line)
    pass

# ==================== MISSING SEGMENT 3 ====================
def brute_force_caesar(ciphertext):
    """
    Try all 25 possible shifts to crack the cipher
    Returns list of (shift, decrypted_text) tuples
    """
    results = []
    
    # MISSING: Loop through shifts 1 to 25
    # MISSING: Decrypt ciphertext with each shift
    # MISSING: Add (shift, decrypted) to results list
    # YOUR CODE HERE (3-4 lines)
    
    return results

# ==================== MISSING SEGMENT 4 ====================
def frequency_analysis(text):
    """
    Count letter frequency in text (A-Z only, ignore case)
    Returns dictionary of letter -> count
    """
    freq = {}
    
    # MISSING: Convert text to uppercase
    # MISSING: Loop through each character
    # MISSING: If character is A-Z, add to frequency dict
    # YOUR CODE HERE (5-6 lines)
    
    return freq

# ==================== MISSING SEGMENT 5 ====================
def smart_crack(ciphertext):
    """
    Use frequency analysis to crack cipher without brute force
    Most common letter in English is 'E' (about 12.7%)
    """
    # Get frequency of letters in ciphertext
    freq = frequency_analysis(ciphertext)
    
    # MISSING: Find most common letter in ciphertext
    # MISSING: Assume it corresponds to 'E'
    # MISSING: Calculate shift = (most_common - 'E') % 26
    # MISSING: Decrypt with that shift
    # YOUR CODE HERE (8-10 lines)
    
    pass

# ==================== MISSING SEGMENT 6 ====================
def is_english(text, threshold=0.7):
    """
    Simple check if text is English using common words
    Returns True if likely English
    """
    common_words = ['the', 'be', 'to', 'of', 'and', 'a', 'in', 'that', 
                    'have', 'i', 'it', 'for', 'not', 'on', 'with', 'he',
                    'as', 'you', 'do', 'at', 'this', 'but', 'his', 'by']
    
    words = text.lower().split()
    if not words:
        return False
    
    # MISSING: Count how many words are in common_words list
    # MISSING: Calculate percentage
    # MISSING: Return True if percentage >= threshold
    # YOUR CODE HERE (4-5 lines)
    
    pass

# ==================== MISSING SEGMENT 7 ====================
def vigenere_encrypt(text, keyword):
    """
    EXTENSION: Vigenère cipher (polyalphabetic)
    More secure than Caesar - uses keyword to determine shift
    """
    result = ""
    keyword_repeated = ""
    
    # MISSING: Repeat keyword to match text length
    # MISSING: Convert letters to numbers (A=0, B=1, etc.)
    # MISSING: Shift each letter by keyword letter value
    # YOUR CODE HERE (10-12 lines)
    
    return result

# ==================== USER INTERFACE ====================
def show_menu():
    """Display main menu"""
    print("\n" + "="*60)
    print("🔐 CRYPTOCRACKER LAB - Caesar Cipher Workshop 🔐")
    print("="*60)
    print("\n1. Encrypt a message")
    print("2. Decrypt a message (known shift)")
    print("3. Brute force crack (try all shifts)")
    print("4. Smart crack (frequency analysis)")
    print("5. Frequency analysis tool")
    print("6. Challenge mode (crack this message)")
    print("7. View hints")
    print("8. View questionnaire")
    print("9. Exit")
    return input("\nChoice: ")

def encrypt_menu():
    """Encryption interface"""
    print("\n--- ENCRYPTION MODE ---")
    message = input("Enter message to encrypt: ")
    
    # MISSING: Get shift from user (1-25)
    # MISSING: Call caesar_encrypt
    # MISSING: Display encrypted message
    # YOUR CODE HERE (4-5 lines)
    pass

def decrypt_menu():
    """Decryption with known shift"""
    print("\n--- DECRYPTION MODE ---")
    message = input("Enter message to decrypt: ")
    shift = int(input("Enter shift key (1-25): "))
    
    # MISSING: Call caesar_decrypt
    # MISSING: Display decrypted message
    # YOUR CODE HERE (2-3 lines)
    pass

def brute_force_menu():
    """Brute force attack interface"""
    print("\n--- BRUTE FORCE ATTACK ---")
    ciphertext = input("Enter ciphertext to crack: ")
    
    results = brute_force_caesar(ciphertext)
    
    print("\nAttempting all 25 shifts...")
    time.sleep(1)
    
    # MISSING: Loop through results and display each
    # MISSING: Use is_english() to highlight likely matches
    # YOUR CODE HERE (5-6 lines)
    pass

def smart_crack_menu():
    """Frequency analysis attack"""
    print("\n--- SMART CRACK (Frequency Analysis) ---")
    ciphertext = input("Enter ciphertext to crack: ")
    
    # MISSING: Call smart_crack function
    # MISSING: Display the cracked message and shift
    # YOUR CODE HERE (3-4 lines)
    pass

def frequency_menu():
    """Frequency analysis tool"""
    print("\n--- FREQUENCY ANALYSIS TOOL ---")
    text = input("Enter text to analyze: ")
    
    freq = frequency_analysis(text)
    
    print("\nLetter frequencies:")
    # MISSING: Sort and display frequencies
    # MISSING: Show as percentages
    # YOUR CODE HERE (5-6 lines)
    pass

def challenge_mode():
    """Pre-defined challenge for students to crack"""
    challenges = [
        "Wkh txlfne urzq ira mxpsv ryhu wkh odcb grj",
        "Olssv dvysk aoha pz zljbyla fvb jyfr aopz",
        "Gur pbqr vf nf fvzcyr nf guvf"
    ]
    
    print("\n--- CHALLENGE MODE ---")
    print("Crack these Caesar ciphers:\n")
    
    for i, challenge in enumerate(challenges, 1):
        print(f"Challenge {i}: {challenge}")
        
        # MISSING: Call brute_force_caesar on challenge
        # MISSING: Display only the English-looking result
        # YOUR CODE HERE (5-6 lines)
        
        input("\nPress Enter for next challenge...")

def load_hints():
    """Load hints from missing_segments.txt"""
    try:
        with open("missing_segments.txt", "r") as f:
            print("\n" + "="*60)
            print("📚 HINTS FOR MISSING SEGMENTS")
            print("="*60)
            print(f.read())
    except FileNotFoundError:
        print("\nQuick hints:")
        print("- Caesar cipher: shift letters by fixed amount")
        print("- 'A' ASCII = 65, 'a' ASCII = 97")
        print("- Use ord() and chr() to convert")
        print("- Modulo 26 wraps around the alphabet")

def show_questionnaire():
    """Display questionnaire"""
    try:
        with open("questions.txt", "r") as f:
            print("\n" + "="*60)
            print("📝 CRYPTOGRAPHY QUESTIONNAIRE")
            print("="*60)
            print(f.read())
        print("\nEdit 'questions.txt' directly with your answers.")
    except FileNotFoundError:
        print("Creating questions.txt template...")
        template = """CryptoCracker Lab Questionnaire
Student Name: _______________

1. Why is Caesar cipher considered weak encryption?

Answer: 

2. How many possible keys does Caesar cipher have? Why?

Answer: 

3. What makes frequency analysis effective against Caesar cipher?

Answer: 

4. How would you modify Caesar cipher to make it stronger?

Answer: 

5. In real-world cryptography, why do we use keys with millions of possibilities?

Answer: 

6. What's the difference between encryption and encoding?

Answer: 

7. How would you crack a message with no spaces?

Answer: 

8. Why does Vigenère cipher resist frequency analysis better?

Answer: 
"""
        with open("questions.txt", "w") as f:
            f.write(template)
        print("Created questions.txt - please fill it out!")

# ==================== MAIN PROGRAM ====================
def main():
    """Main program loop"""
    print("\n🔓 WELCOME TO CRYPTOCRACKER LAB 🔓")
    print("Learn how Caesar cipher works - then break it!")
    print("Complete all MISSING segments marked in the code\n")
    
    while True:
        choice = show_menu()
        
        if choice == "1":
            encrypt_menu()
        elif choice == "2":
            decrypt_menu()
        elif choice == "3":
            brute_force_menu()
        elif choice == "4":
            smart_crack_menu()
        elif choice == "5":
            frequency_menu()
        elif choice == "6":
            challenge_mode()
        elif choice == "7":
            load_hints()
        elif choice == "8":
            show_questionnaire()
        elif choice == "9":
            print("\nGoodbye! Keep cracking! 🔐")
            break
        else:
            print("Invalid choice. Try again.")

# ==================== ENTRY POINT ====================
if __name__ == "__main__":
    main()