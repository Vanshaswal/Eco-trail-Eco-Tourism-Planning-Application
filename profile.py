
import tkinter as tk
from tkinter import messagebox
from database import (
    get_user_profile,
    update_user_profile,
    update_user_password
)


class UserProfile:

    def __init__(self, root, user_id):
        self.root = root
        self.user_id = user_id

        self.root.title("EcoTrail - My Profile")
        self.root.geometry("600x700")
        self.root.minsize(500, 620)
        self.root.configure(bg="#EAF5EA")

        profile = get_user_profile(user_id)

        if not profile:
            messagebox.showerror(
                "Error",
                "Profile not found.",
                parent=self.root
            )
            self.root.destroy()
            return

        self.create_page(profile)

    def create_label(self, parent, text):
        tk.Label(
            parent,
            text=text,
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#246B3C",
            anchor="w"
        ).pack(fill="x", pady=(10, 5))

    def create_entry(self, parent, show=None):
        entry = tk.Entry(
            parent,
            font=("Arial", 12),
            bg="#F7FBF7",
            fg="#333333",
            relief="solid",
            bd=1,
            show=show
        )
        entry.pack(fill="x", ipady=7)
        return entry

    def create_button(self, parent, text, command):
        button = tk.Button(
            parent,
            text=text,
            command=command,
            bg="#287A45",
            fg="white",
            activebackground="#1B5E32",
            activeforeground="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            cursor="hand2",
            pady=9
        )

        button.bind(
            "<Enter>",
            lambda event: button.config(bg="#1B5E32")
        )
        button.bind(
            "<Leave>",
            lambda event: button.config(bg="#287A45")
        )

        return button

    def create_page(self, profile):

        container = tk.Frame(
            self.root,
            bg="#EAF5EA"
        )
        container.pack(
            fill="both",
            expand=True,
            padx=45,
            pady=20
        )

        tk.Label(
            container,
            text="🌿 My Profile",
            font=("Arial", 24, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(5, 5))

        tk.Label(
            container,
            text="Manage your EcoTrail account",
            font=("Arial", 12),
            bg="#EAF5EA",
            fg="#666666"
        ).pack(pady=(0, 15))

        # White profile panel
        panel = tk.Frame(
            container,
            bg="white",
            padx=30,
            pady=20,
            highlightbackground="#CDE5D0",
            highlightthickness=1
        )
        panel.pack(fill="both", expand=True)

        tk.Label(
            panel,
            text="Personal Information",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#246B3C"
        ).pack(anchor="w", pady=(0, 5))

        self.create_label(panel, "Full Name")
        self.name_entry = self.create_entry(panel)
        self.name_entry.insert(0, profile[0])

        self.create_label(panel, "Email Address")
        self.email_entry = self.create_entry(panel)
        self.email_entry.insert(0, profile[1])

        self.create_button(
            panel,
            "Update Profile",
            self.update_profile
        ).pack(fill="x", pady=(18, 15))

        # Divider
        tk.Frame(
            panel,
            bg="#DDEBDD",
            height=1
        ).pack(fill="x", pady=(0, 15))

        tk.Label(
            panel,
            text="Change Password",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#246B3C"
        ).pack(anchor="w", pady=(0, 5))

        self.create_label(panel, "New Password")
        self.password_entry = self.create_entry(
            panel, show="*"
        )

        self.create_label(panel, "Confirm Password")
        self.confirm_password_entry = self.create_entry(
            panel, show="*"
        )

        self.show_password = tk.BooleanVar(value=False)

        tk.Checkbutton(
            panel,
            text="Show Password",
            variable=self.show_password,
            command=self.toggle_password,
            bg="white",
            fg="#555555",
            activebackground="white",
            font=("Arial", 10)
        ).pack(anchor="w", pady=(8, 0))

        self.create_button(
            panel,
            "Change Password",
            self.change_password
        ).pack(fill="x", pady=(15, 5))

    def toggle_password(self):
        show = "" if self.show_password.get() else "*"

        self.password_entry.config(show=show)
        self.confirm_password_entry.config(show=show)

    def update_profile(self):
        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()

        if not name or not email:
            messagebox.showwarning(
                "Warning",
                "Please fill all fields.",
                parent=self.root
            )
            return

        if "@" not in email or "." not in email:
            messagebox.showwarning(
                "Warning",
                "Please enter a valid email.",
                parent=self.root
            )
            return

        try:
            success = update_user_profile(
                self.user_id,
                name,
                email
            )

            if success:
                messagebox.showinfo(
                    "Success",
                    "Profile updated successfully!",
                    parent=self.root
                )
            else:
                messagebox.showerror(
                    "Error",
                    "This email is already registered.",
                    parent=self.root
                )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to update profile:\n{error}",
                parent=self.root
            )

    def change_password(self):
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()

        if len(password) < 6:
            messagebox.showwarning(
                "Warning",
                "Password must contain at least 6 characters.",
                parent=self.root
            )
            return

        if password != confirm_password:
            messagebox.showwarning(
                "Password Mismatch",
                "Both passwords must match.",
                parent=self.root
            )
            return

        try:
            update_user_password(
                self.user_id,
                password
            )

            self.password_entry.delete(0, tk.END)
            self.confirm_password_entry.delete(0, tk.END)

            messagebox.showinfo(
                "Success",
                "Password changed successfully!",
                parent=self.root
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to change password:\n{error}",
                parent=self.root
            )
