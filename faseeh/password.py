import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    """Handles the logic for generating the password based on user input."""
    try:
        # Get the length from the user input
        length = int(length_entry.get())
        
        # Ensure the length is a valid positive number
        if length <= 0:
            messagebox.showerror("Invalid Input", "Password length must be greater than 0.")
            return

        # Define the pool of characters to choose from (letters, numbers, and symbols)
        characters = string.ascii_letters + string.digits + string.punctuation
        
        # Generate the password using a list comprehension and random.choice
        password = ''.join(random.choice(characters) for _ in range(length))
        
        # Print the password to the terminal/console (as requested)
        print(f"Generated Password: {password}")
        
        # Display the password in the GUI
        result_var.set(password)
        
    except ValueError:
        # Handle cases where the user types letters instead of numbers
        messagebox.showerror("Invalid Input", "Please enter a valid whole number.")

# --- GUI Setup ---

# Create the main application window
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x250")
root.config(padx=20, pady=20)

# Instruction Label
instruction_label = tk.Label(root, text="Enter Desired Password Length:", font=("Arial", 12))
instruction_label.pack(pady=(0, 10))

# User Input Field (Entry box)
length_entry = tk.Entry(root, font=("Arial", 12), width=10, justify="center")
length_entry.pack(pady=5)

# Generate Button
generate_btn = tk.Button(root, text="Generate Password", command=generate_password, font=("Arial", 11, "bold"), bg="#4CAF50", fg="white")
generate_btn.pack(pady=15)

# Password Display Field (Read-only entry box so the user can easily copy it)
result_var = tk.StringVar()
result_entry = tk.Entry(root, textvariable=result_var, font=("Courier", 12), state="readonly", width=30, justify="center")
result_entry.pack(pady=5)

# Run the application loop
root.mainloop()