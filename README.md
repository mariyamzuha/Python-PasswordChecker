# Password Checker

A small Tkinter app that tells you how strong a password is.This project was developed as part of my university programming coursework. 
It was an opportunity to apply Python programming concepts to a practical cybersecurity-related problem: evaluating password strength and identifying commonly used passwords.

## Common password check

The program first checks your password against a list of common passwords and also catches things like `P@ssw0rd`.

The list is compiled from the global and UAE lists in [NordPass's Most Common Passwords](https://nordpass.com/most-common-passwords-list/) (2026 edition). NordPass and its research partners built their ranking from passwords exposed in public data breaches and on the dark web between September 2025 and September 2026.

This matters because a password can have capitals, numbers and symbols and still be easy to guess. `Password@123` meets all five rules in this app, but it's on the list, so it's rated Weak.

## Scoring

If a password isn't caught by that check, it gets a point for each of these:

- at least 8 characters
- an uppercase letter
- a lowercase letter
- a number
- a symbol

0–2 points is Weak, 3–4 is Medium, 5 is Strong. The app also lists what's missing.

## Limitations

This is a learning project, and the common password list is small, so "Strong" doesn't mean a password is completely safe.

## Password list

Compiled from [NordPass's most common passwords](https://nordpass.com/most-common-passwords-list/).
