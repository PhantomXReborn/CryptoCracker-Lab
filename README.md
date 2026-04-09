================================================================================
                         CRYPTOCRACKER LAB
                    Caesar Cipher Cryptography Project
================================================================================

PROJECT OVERVIEW
================================================================================
Learn how encryption works by building a Caesar cipher toolkit.
Encrypt messages, decrypt with keys, and crack codes without knowing the key!

FILES INCLUDED
================================================================================
main.py              - Main crypto code (has MISSING segments)
questions.txt        - Student questionnaire (fill in answers)
missing_segments.txt - Hints for completing the code
guidance.txt         - Step-by-step tutorial
README.txt           - This file

QUICK START (5 minutes)
================================================================================
1. Save all files in one folder
2. Open terminal in that folder
3. Run: python main.py
4. Select option 7 to see hints
5. Open main.py and find # MISSING comments
6. Complete all 7 missing segments
7. Test with options 1-6

MISSING SEGMENTS (7 total)
================================================================================
[ ] 1. caesar_encrypt() - Shift letters forward
[ ] 2. caesar_decrypt() - Shift letters backward
[ ] 3. brute_force_caesar() - Try all 25 shifts
[ ] 4. frequency_analysis() - Count letter occurrences
[ ] 5. smart_crack() - Find shift using letter frequency
[ ] 6. is_english() - Detect if text is English
[ ] 7. vigenere_encrypt() - Stronger cipher (bonus)

TEST YOUR CODE
================================================================================
Test encryption:
Input: "HELLO", shift 3
Output should be: "KHOOR"

Test decryption:
Input: "KHOOR", shift 3
Output should be: "HELLO"

Test brute force:
Input: "Wkh"
Should find shift 3 gives "The"

CHALLENGE MODE (Option 6)
================================================================================
Crack these three messages:

1. "Wkh txlfne urzq ira mxpsv ryhu wkh odcb grj"
2. "Olssv dvysk aoha pz zljbyfa fvb jyfr aopz"
3. "Gur pbqr vf nf fvzcyr nf guvf"

(Hint: First one is a famous pangram)

QUESTIONNAIRE TOPICS (8 questions)
================================================================================
- Why Caesar cipher is weak
- How many keys possible
- Frequency analysis explanation
- Common letter frequencies
- Improving Caesar cipher
- Modern vs ancient crypto
- Encryption vs encoding
- Cracking without spaces

EXTENSION IDEAS
================================================================================
Easy: Add ROT13, file encryption, random shifts
Medium: Letter frequency chart, number support
Hard: Vigenère cipher, bigram analysis, GUI

GRADING (100 points)
================================================================================
Code Completion (60 points) - 7 segments
Questionnaire (40 points) - 8 questions + challenge results

COMMON ERRORS & SOLUTIONS
================================================================================
ERROR: "ord() expected a character"
FIX: Check you're looping through each character

ERROR: "Wrapping doesn't work (Z becomes [)"
FIX: Use modulo 26: (value + shift) % 26

ERROR: "Decryption gives wrong result"
FIX: Call caesar_encrypt with -shift

ERROR: "Spaces disappear"
FIX: Add else: result += char for non-letters

FUN FACTS
================================================================================
- Julius Caesar used shift 3 for military messages
- ROT13 (shift 13) is its own inverse (encrypt twice = original)
- Modern AES uses 2^128 possible keys (vs 25 for Caesar!)
- Frequency analysis was invented in the 9th century

================================================================================
              COMPLETE ALL MISSING SEGMENTS
              CRACK THE CHALLENGES
              BECOME A CRYPTO MASTER! 🔐
================================================================================