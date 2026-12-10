
import tkinter as tk

parent = tk.Tk()
parent.title("Password Checker")
parent.geometry("350x300")

password_list = []

try:

        with open("common_passwords.txt", "r",encoding="utf-8") as file:
            for line in file:
                password_list.append(line.strip())

except FileNotFoundError:
    password_list = None

def check_strength():

    password = entry.get()

    if password == "":
        result_label.config(text="Please enter a password.", fg="red")
        tips_label.config(text="")
        return

    if password_list is not None:

        lower = password.lower()

        base = lower.replace("@", "a").replace("0", "o").replace("$", "s").replace("3", "e").replace("1", "i")

        if lower in password_list or (base != "" and base in password_list):
            result_label.config(
                text="Weak: common password pattern detected!",
                fg="red"
            )

            tips_label.config(
                text="This is a common password, or a common word with numbers or symbols added."
            )
            return


    has_upper = False
    has_lower = False
    has_digit = False
    has_symbol = False

    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        else:
            has_symbol = True

    score = 0
    tips = []

    if len(password) >= 8:
        score += 1
    else:
        tips.append("Use at least 8 characters")

    if has_upper:
        score += 1
    else:
        tips.append("Add an uppercase letter")

    if has_lower:
        score += 1
    else:
        tips.append("Add a lowercase letter")

    if has_digit:
        score += 1
    else:
        tips.append("Add a number")

    if has_symbol:
        score += 1
    else:
        tips.append("Add a symbol like @ or #")

    if score <= 2:
        result_label.config(text="Weak", fg="red")
    elif score <= 4:
        result_label.config(text="Medium", fg="orange")
    else:
        result_label.config(text="Strong", fg="green")

    tips_label.config(text= "\n".join(tips))


title_label = tk.Label(
    parent,
    text="Password Checker",
    font=("Arial", 16, "bold")
)
title_label.pack(pady=15)

entry = tk.Entry(parent, width=30, show="*")
entry.pack(pady=5)

check_button = tk.Button(
    parent,
    text="Check Password",
    command=check_strength
)
check_button.pack(pady=10)

result_label = tk.Label(
    parent,
    text="",
    font=("Arial", 11, "bold")
)
result_label.pack(pady=5)

tips_label = tk.Label(
    parent,
    text="",
    font=("Arial", 9),
    justify="left",
    wraplength=320
)
tips_label.pack(pady=5)

parent.mainloop()
