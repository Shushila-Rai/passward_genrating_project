import tkinter as tk
from tkinter import messagebox
import secrets
import string

def generate_password():
    """Generates the password based on GUI inputs."""
    try:
        # Get the requested length from the input field
        length = int(length_var.get())
        if length < 1:
            messagebox.showerror("Error", "Password length must be at least 1.")
            return
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for length.")
        return

    # Build the character pool based on checkboxes
    character_pool = string.ascii_lowercase
    if upper_var.get():
        character_pool += string.ascii_uppercase
    if numbers_var.get():
        character_pool += string.digits
    if symbols_var.get():
        character_pool += string.punctuation

    # Check if pool is empty
    if not character_pool:
        messagebox.showerror("Error", "Please select at least one character type.")
        return

    # Generate the password
    password = ''.join(secrets.choice(character_pool) for _ in range(length))
    
    # Update the result field
    result_var.set(password)

def copy_to_clipboard():
    """Copies the generated password to the computer's clipboard."""
    generated_password = result_var.get()
    if generated_password:
        window.clipboard_clear()
        window.clipboard_append(generated_password)
        messagebox.showinfo("Success", "Password copied to clipboard!")
    else:
        messagebox.showwarning("Warning", "No password to copy yet.")

# --- GUI Setup --- #

# 1. Create the main window
window = tk.Tk()
window.title("Secure Password Generator")
window.geometry("350x350")
window.resizable(False, False)
window.config(padx=20, pady=20)

# 2. Variables to store user inputs
length_var = tk.StringVar(value="12")  # Default length is 12
upper_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)
result_var = tk.StringVar()

# 3. Create Widgets (Labels, Inputs, Checkboxes, Buttons)
# Length Input
length_label = tk.Label(window, text="Password Length:")
length_label.pack(pady=(0, 5))
length_entry = tk.Entry(window, textvariable=length_var, width=10, justify="center")
length_entry.pack(pady=(0, 15))

# Checkboxes for options
upper_check = tk.Checkbutton(window, text="Include Uppercase Letters", variable=upper_var)
upper_check.pack(anchor="w")

numbers_check = tk.Checkbutton(window, text="Include Numbers", variable=numbers_var)
numbers_check.pack(anchor="w")

symbols_check = tk.Checkbutton(window, text="Include Symbols", variable=symbols_var)
symbols_check.pack(anchor="w", pady=(0, 15))

# Generate Button
generate_btn = tk.Button(window, text="Generate Password", command=generate_password, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
generate_btn.pack(pady=10, fill="x")

# Result Display
result_entry = tk.Entry(window, textvariable=result_var, font=("Arial", 14), justify="center", state="readonly")
result_entry.pack(pady=5, fill="x")

# Copy Button
copy_btn = tk.Button(window, text="Copy to Clipboard", command=copy_to_clipboard)
copy_btn.pack(pady=5)

# 4. Start the app loop
window.mainloop()