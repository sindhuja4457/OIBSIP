
import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
import secrets
import string
import pyperclip


ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class SecureKeyApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SECUREKEY | Password Generator")
        self.geometry("1100x760")
        self.minsize(900, 680)
        self.configure(fg_color="#0B1120")

        self.history = []
        self.current_password = ""

        self.length_var = tk.IntVar(value=16)
        self.upper_var = tk.BooleanVar(value=True)
        self.lower_var = tk.BooleanVar(value=True)
        self.digit_var = tk.BooleanVar(value=True)
        self.symbol_var = tk.BooleanVar(value=True)
        self.ambiguous_var = tk.BooleanVar(value=False)
        self.show_password_var = tk.BooleanVar(value=True)

        self.create_interface()

    def create_interface(self):

        # Header
        header = ctk.CTkFrame(
            self, fg_color="#111C30", corner_radius=0, height=90
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        ctk.CTkLabel(
            header,
            text="◆  SECUREKEY",
            font=("Arial", 25, "bold"),
            text_color="#60A5FA"
        ).pack(side="left", padx=35, pady=20)

        ctk.CTkLabel(
            header,
            text="ADVANCED PASSWORD GENERATOR",
            font=("Arial", 11, "bold"),
            text_color="#94A3B8"
        ).pack(side="right", padx=35)

        # Main content
        body = ctk.CTkFrame(self, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=28, pady=24)

        body.grid_columnconfigure(0, weight=1)
        body.grid_columnconfigure(1, weight=1)
        body.grid_rowconfigure(0, weight=1)

        # Left settings panel
        settings = ctk.CTkFrame(
            body, fg_color="#111C30", corner_radius=18
        )
        settings.grid(
            row=0, column=0, sticky="nsew", padx=(0, 12)
        )

        ctk.CTkLabel(
            settings,
            text="Password Settings",
            font=("Arial", 21, "bold"),
            text_color="white"
        ).pack(anchor="w", padx=25, pady=(25, 5))

        ctk.CTkLabel(
            settings,
            text="Customize your password requirements",
            font=("Arial", 12),
            text_color="#94A3B8"
        ).pack(anchor="w", padx=25, pady=(0, 25))

        self.length_display = ctk.CTkLabel(
            settings,
            text="Password Length       16",
            font=("Arial", 14, "bold"),
            text_color="#60A5FA"
        )
        self.length_display.pack(anchor="w", padx=25)

        self.length_slider = ctk.CTkSlider(
            settings,
            from_=8,
            to=128,
            number_of_steps=120,
            variable=self.length_var,
            command=self.update_length,
            progress_color="#3B82F6",
            button_color="#60A5FA"
        )
        self.length_slider.pack(fill="x", padx=25, pady=(12, 25))

        ctk.CTkLabel(
            settings,
            text="CHARACTER TYPES",
            font=("Arial", 12, "bold"),
            text_color="#94A3B8"
        ).pack(anchor="w", padx=25, pady=(0, 12))

        self.add_checkbox(
            settings, "Uppercase letters  (A-Z)", self.upper_var
        )
        self.add_checkbox(
            settings, "Lowercase letters  (a-z)", self.lower_var
        )
        self.add_checkbox(
            settings, "Numbers  (0-9)", self.digit_var
        )
        self.add_checkbox(
            settings, "Symbols  (!@#$...)", self.symbol_var
        )

        ctk.CTkFrame(
            settings, height=1, fg_color="#263449"
        ).pack(fill="x", padx=25, pady=18)

        ctk.CTkLabel(
            settings,
            text="ADDITIONAL SECURITY",
            font=("Arial", 12, "bold"),
            text_color="#94A3B8"
        ).pack(anchor="w", padx=25, pady=(0, 10))

        self.add_checkbox(
            settings,
            "Exclude ambiguous characters (0, O, l, 1)",
            self.ambiguous_var
        )

        # Right panel
        result = ctk.CTkFrame(
            body, fg_color="#111C30", corner_radius=18
        )
        result.grid(
            row=0, column=1, sticky="nsew", padx=(12, 0)
        )

        ctk.CTkLabel(
            result,
            text="Your Secure Password",
            font=("Arial", 21, "bold"),
            text_color="white"
        ).pack(anchor="w", padx=25, pady=(25, 5))

        ctk.CTkLabel(
            result,
            text="Generate a strong password instantly",
            font=("Arial", 12),
            text_color="#94A3B8"
        ).pack(anchor="w", padx=25, pady=(0, 25))

        self.password_entry = ctk.CTkEntry(
            result,
            height=58,
            font=("Consolas", 17),
            fg_color="#0B1120",
            border_color="#263449",
            text_color="#4ADE80",
            corner_radius=10,
            placeholder_text="Your password will appear here"
        )
        self.password_entry.pack(fill="x", padx=25, pady=5)

        self.show_checkbox = ctk.CTkCheckBox(
            result,
            text="Show password",
            variable=self.show_password_var,
            command=self.toggle_password,
            font=("Arial", 11),
            text_color="#CBD5E1",
            fg_color="#2563EB",
            hover_color="#1D4ED8"
        )
        self.show_checkbox.pack(anchor="w", padx=25, pady=12)

        self.generate_button = ctk.CTkButton(
            result,
            text="⚡  GENERATE PASSWORD",
            height=48,
            font=("Arial", 14, "bold"),
            corner_radius=10,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=self.generate_password
        )
        self.generate_button.pack(fill="x", padx=25, pady=(8, 12))

        self.copy_button = ctk.CTkButton(
            result,
            text="▣  COPY TO CLIPBOARD",
            height=43,
            font=("Arial", 13, "bold"),
            corner_radius=10,
            fg_color="#059669",
            hover_color="#047857",
            command=self.copy_password
        )
        self.copy_button.pack(fill="x", padx=25, pady=5)

        # Strength section
        ctk.CTkLabel(
            result,
            text="PASSWORD STRENGTH",
            font=("Arial", 12, "bold"),
            text_color="#94A3B8"
        ).pack(anchor="w", padx=25, pady=(28, 8))

        self.strength_label = ctk.CTkLabel(
            result,
            text="Not generated",
            font=("Arial", 16, "bold"),
            text_color="#FBBF24"
        )
        self.strength_label.pack(anchor="w", padx=25)

        self.strength_bar = ctk.CTkProgressBar(
            result,
            height=9,
            corner_radius=5,
            progress_color="#64748B",
            fg_color="#263449"
        )
        self.strength_bar.pack(fill="x", padx=25, pady=12)
        self.strength_bar.set(0)

        ctk.CTkFrame(
            result, height=1, fg_color="#263449"
        ).pack(fill="x", padx=25, pady=15)

        # History section
        history_header = ctk.CTkFrame(
            result, fg_color="transparent"
        )
        history_header.pack(fill="x", padx=25)

        ctk.CTkLabel(
            history_header,
            text="RECENT PASSWORDS",
            font=("Arial", 12, "bold"),
            text_color="#94A3B8"
        ).pack(side="left")

        ctk.CTkButton(
            history_header,
            text="Clear",
            width=65,
            height=27,
            fg_color="#263449",
            hover_color="#334155",
            command=self.clear_history
        ).pack(side="right")

        self.history_box = ctk.CTkTextbox(
            result,
            height=125,
            font=("Consolas", 12),
            fg_color="#0B1120",
            text_color="#CBD5E1",
            corner_radius=10,
            border_width=1,
            border_color="#263449"
        )
        self.history_box.pack(fill="both", expand=True, padx=25, pady=12)
        self.history_box.configure(state="disabled")

        # Footer
        ctk.CTkLabel(
            self,
            text="SECUREKEY  •  Python  •  CustomTkinter  •  secrets  •  pyperclip",
            font=("Arial", 10),
            text_color="#64748B"
        ).pack(pady=(0, 14))

    def add_checkbox(self, parent, text, variable):
        ctk.CTkCheckBox(
            parent,
            text=text,
            variable=variable,
            font=("Arial", 12),
            text_color="#E2E8F0",
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            checkbox_width=20,
            checkbox_height=20
        ).pack(anchor="w", padx=25, pady=9)

    def update_length(self, value):
        length = round(float(value))
        self.length_var.set(length)
        self.length_display.configure(
            text=f"Password Length       {length}"
        )

    def toggle_password(self):
        if self.show_password_var.get():
            self.password_entry.configure(show="")
        else:
            self.password_entry.configure(show="•")

    def generate_password(self):

        length = self.length_var.get()

        groups = []

        if self.upper_var.get():
            groups.append(string.ascii_uppercase)

        if self.lower_var.get():
            groups.append(string.ascii_lowercase)

        if self.digit_var.get():
            groups.append(string.digits)

        if self.symbol_var.get():
            groups.append("!@#$%^&*()-_=+[]{};:,.?")

        if length < 8 or length > 128:
            messagebox.showerror(
                "Invalid Length",
                "Choose a password length between 8 and 128."
            )
            return

        if len(groups) < 2:
            messagebox.showerror(
                "Character Selection",
                "Please select at least TWO character types."
            )
            return

        ambiguous = "0OIl"

        if self.ambiguous_var.get():
            groups = [
                "".join(c for c in group if c not in ambiguous)
                for group in groups
            ]

        if any(not group for group in groups):
            messagebox.showerror(
                "Invalid Selection",
                "A selected character group has no available characters."
            )
            return

        all_characters = "".join(groups)

        # Guarantee at least one character from each selected group
        password_chars = [
            secrets.choice(group) for group in groups
        ]

        # Fill remaining positions securely
        for _ in range(length - len(password_chars)):
            password_chars.append(
                secrets.choice(all_characters)
            )

        # Securely shuffle the characters
        secrets.SystemRandom().shuffle(password_chars)

        password = "".join(password_chars)

        self.current_password = password

        self.password_entry.delete(0, "end")
        self.password_entry.insert(0, password)

        # Automatically copy generated password
        try:
            pyperclip.copy(password)
        except Exception:
            messagebox.showwarning(
                "Clipboard",
                "Password generated, but automatic clipboard copying failed."
            )

        self.update_strength(length, len(groups))
        self.update_history(password)

    def update_strength(self, length, diversity):

        if length < 12 or diversity == 2:
            label = "Weak"
            score = 0.33
            color = "#F87171"

        elif length < 16 or diversity == 3:
            label = "Medium"
            score = 0.66
            color = "#FBBF24"

        else:
            label = "Strong"
            score = 1.0
            color = "#4ADE80"

        self.strength_label.configure(
            text=label, text_color=color
        )

        self.strength_bar.configure(
            progress_color=color
        )
        self.strength_bar.set(score)

    def copy_password(self):

        if not self.current_password:
            messagebox.showwarning(
                "No Password",
                "Generate a password first."
            )
            return

        try:
            pyperclip.copy(self.current_password)
            messagebox.showinfo(
                "Copied",
                "Password copied to clipboard successfully!"
            )
        except Exception:
            messagebox.showerror(
                "Clipboard Error",
                "Unable to copy the password."
            )

    def update_history(self, password):

        self.history.insert(0, password)
        self.history = self.history[:5]

        self.history_box.configure(state="normal")
        self.history_box.delete("1.0", "end")

        for index, item in enumerate(self.history, start=1):
            self.history_box.insert(
                "end", f"{index}.  {item}\n\n"
            )

        self.history_box.configure(state="disabled")

    def clear_history(self):
        self.history.clear()

        self.history_box.configure(state="normal")
        self.history_box.delete("1.0", "end")
        self.history_box.configure(state="disabled")


if __name__ == "__main__":
    app = SecureKeyApp()
    app.mainloop()
