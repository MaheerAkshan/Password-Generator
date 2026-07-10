import tkinter as tk
from tkinter import ttk, messagebox
import random
import string

class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Generator")
        self.root.geometry("500x450")
        self.root.resizable(False, False)
        
        # Main container
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Output frame (initially hidden)
        self.output_frame = tk.Frame(self.root)
        
        self.create_input_interface()
        self.create_output_interface()
        
        # Start with input interface visible
        self.show_input_interface()
    
    def create_input_interface(self):
        """Create the password configuration interface"""
        # Title
        title_label = tk.Label(
            self.main_frame,
            text="Password Generator",
            font=('Arial', 20, 'bold'),
            pady=10
        )
        title_label.pack()
        
        # Description
        desc_label = tk.Label(
            self.main_frame,
            text="Configure your password requirements below:",
            font=('Arial', 10),
            pady=5
        )
        desc_label.pack()
        
        # Length selection
        length_frame = tk.Frame(self.main_frame)
        length_frame.pack(pady=10, fill=tk.X)
        
        tk.Label(
            length_frame,
            text="Password Length:",
            font=('Arial', 10)
        ).pack(side=tk.LEFT)
        
        self.length_var = tk.IntVar(value=12)
        self.length_slider = tk.Scale(
            length_frame,
            from_=8,
            to=32,
            orient=tk.HORIZONTAL,
            variable=self.length_var,
            length=200
        )
        self.length_slider.pack(side=tk.RIGHT, padx=10)
        
        # Complexity options
        complexity_frame = tk.LabelFrame(
            self.main_frame,
            text="Character Types",
            font=('Arial', 10),
            padx=10,
            pady=10
        )
        complexity_frame.pack(pady=10, fill=tk.X)
        
        self.upper_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            complexity_frame,
            text="Uppercase Letters (A-Z)",
            variable=self.upper_var,
            font=('Arial', 9)
        ).pack(anchor=tk.W)
        
        self.lower_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            complexity_frame,
            text="Lowercase Letters (a-z)",
            variable=self.lower_var,
            font=('Arial', 9)
        ).pack(anchor=tk.W)
        
        self.digits_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            complexity_frame,
            text="Digits (0-9)",
            variable=self.digits_var,
            font=('Arial', 9)
        ).pack(anchor=tk.W)
        
        self.symbols_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            complexity_frame,
            text="Symbols (!@#$%^&*)",
            variable=self.symbols_var,
            font=('Arial', 9)
        ).pack(anchor=tk.W)
        
        # Generate button
        generate_btn = tk.Button(
            self.main_frame,
            text="Generate Password",
            command=self.generate_password,
            bg='#4CAF50',
            fg='white',
            font=('Arial', 12),
            padx=20,
            pady=5
        )
        generate_btn.pack(pady=20)
    
    def create_output_interface(self):
        """Create the password display interface"""
        # Title
        title_label = tk.Label(
            self.output_frame,
            text="Your Generated Password",
            font=('Arial', 20, 'bold'),
            pady=10
        )
        title_label.pack()
        
        # Password display
        self.password_var = tk.StringVar()
        password_entry = tk.Entry(
            self.output_frame,
            textvariable=self.password_var,
            font=('Courier', 14, 'bold'),
            bd=0,
            relief=tk.FLAT,
            justify=tk.CENTER,
            readonlybackground='white',
            state='readonly'
        )
        password_entry.pack(pady=20, fill=tk.X, padx=20)
        
        # Strength indicator
        self.strength_label = tk.Label(
            self.output_frame,
            text="",
            font=('Arial', 10, 'bold')
        )
        self.strength_label.pack()
        
        # Buttons frame
        buttons_frame = tk.Frame(self.output_frame)
        buttons_frame.pack(pady=20)
        
        # Copy button (now using Tkinter's clipboard)
        copy_btn = tk.Button(
            buttons_frame,
            text="Copy to Clipboard",
            command=self.copy_to_clipboard,
            bg='#2196F3',
            fg='white',
            font=('Arial', 10),
            padx=15,
            pady=5
        )
        copy_btn.pack(side=tk.LEFT, padx=10)
        
        # Regenerate button
        regen_btn = tk.Button(
            buttons_frame,
            text="Generate Another",
            command=self.show_input_interface,
            bg='#FF9800',
            fg='white',
            font=('Arial', 10),
            padx=15,
            pady=5
        )
        regen_btn.pack(side=tk.LEFT, padx=10)
    
    def generate_password(self):
        """Generate password based on user preferences"""
        # Check at least one character type is selected
        if not any([self.upper_var.get(), self.lower_var.get(), 
                   self.digits_var.get(), self.symbols_var.get()]):
            messagebox.showerror("Error", "Please select at least one character type!")
            return
        
        # Build character pool based on selections
        char_pool = ""
        if self.upper_var.get():
            char_pool += string.ascii_uppercase
        if self.lower_var.get():
            char_pool += string.ascii_lowercase
        if self.digits_var.get():
            char_pool += string.digits
        if self.symbols_var.get():
            char_pool += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        # Generate password
        length = self.length_var.get()
        password = ''.join(random.choice(char_pool) for _ in range(length))
        
        # Display password in output interface
        self.password_var.set(password)
        self.show_output_interface()
        
        # Calculate and display strength
        self.display_strength(password)
    
    def display_strength(self, password):
        """Calculate and display password strength"""
        strength = 0
        length = len(password)
        
        # Length contributes to strength
        if length >= 16:
            strength += 3
        elif length >= 12:
            strength += 2
        elif length >= 8:
            strength += 1
        
        # Character variety contributes to strength
        char_types = 0
        if any(c in string.ascii_lowercase for c in password):
            char_types += 1
        if any(c in string.ascii_uppercase for c in password):
            char_types += 1
        if any(c in string.digits for c in password):
            char_types += 1
        if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
            char_types += 1
        
        strength += char_types - 1  # At least 1 type is required
        
        # Set strength text and color
        if strength >= 5:
            text = "Very Strong"
            color = "#4CAF50"
        elif strength >= 3:
            text = "Strong"
            color = "#8BC34A"
        elif strength >= 2:
            text = "Moderate"
            color = "#FFC107"
        else:
            text = "Weak"
            color = "#F44336"
        
        self.strength_label.config(text=f"Password Strength: {text}", fg=color)
    
    def copy_to_clipboard(self):
        """Copy password to clipboard using Tkinter's built-in clipboard"""
        password = self.password_var.get()
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            messagebox.showinfo("Success", "Password copied to clipboard!")
    
    def show_input_interface(self):
        """Show the password configuration screen"""
        self.output_frame.pack_forget()
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
    
    def show_output_interface(self):
        """Show the generated password screen"""
        self.main_frame.pack_forget()
        self.output_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()