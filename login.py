
import tkinter as tk
from tkinter import messagebox
from database import register_user, login_user


class EcoTrailLogin:

    def __init__(self, root):
        self.root = root
        self.root.title("EcoTrail - Login")
        self.root.geometry("650x650")
        self.root.minsize(500, 600)
        self.root.configure(bg="#EAF5EA")

        self.create_login()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_button(self, parent, text, command, primary=True):
        bg = "#287A45" if primary else "#D8EEDB"
        fg = "white" if primary else "#246B3C"

        button = tk.Button(
            parent,
            text=text,
            command=command,
            width=25,
            font=("Arial", 11, "bold"),
            bg=bg,
            fg=fg,
            activebackground="#1B5E32",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            pady=8
        )

        button.bind(
            "<Enter>",
            lambda e: button.config(
                bg="#1B5E32" if primary else "#C5E3CA",
                fg="white" if primary else "#246B3C"
            )
        )

        button.bind(
            "<Leave>",
            lambda e: button.config(bg=bg, fg=fg)
        )

        return button

    
    def create_panel(self, title, subtitle):
        self.clear_window()

        # Main container keeps everything centered
        container = tk.Frame(self.root, bg="#EAF5EA")
        container.pack(expand=True)

        tk.Label(
        container,
            text="🌿 EcoTrail",
            font=("Arial", 28, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(0, 20))

        # Fixed-width white panel
        self.panel = tk.Frame(
            container,
            bg="white",
            width=420,
            padx=40,
            pady=25,
            highlightbackground="#D2E5D5",
            highlightthickness=1
        )
        self.panel.pack()
        self.panel.pack_propagate(False)

        # Allow panel to size naturally to its contents
        self.panel.pack_propagate(True)

        tk.Label(
            self.panel,
            text=title,
            font=("Arial", 21, "bold"),
            bg="white",
            fg="#246B3C"
        ).pack(pady=(0, 5))

        tk.Label(
            self.panel,
            text=subtitle,
            font=("Arial", 10),
            bg="white",
            fg="#777777"
        ).pack(pady=(0, 20))


    def create_entry(self, label, show=None):
        tk.Label(
            self.panel,
            text=label,
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#333333",
            anchor="w"
        ).pack(fill="x", pady=(10, 5))

        entry = tk.Entry(
            self.panel,
            width=32,
            font=("Arial", 12),
            bg="#F7FBF7",
            fg="#222222",
            relief="solid",
            bd=1,
            show=show
        )
        entry.pack(ipady=7)

        return entry


    def create_login(self):
        self.create_panel(
            "Welcome Back!",
            "Login to explore beautiful destinations"
        )

        self.email = self.create_entry("Email Address")
        self.password = self.create_entry("Password", "*")

        self.create_button(
            self.panel,
            "Login",
            self.login
        ).pack(pady=(23, 15))

        tk.Label(
            self.panel,
            text="New to EcoTrail?",
            bg="white",
            font=("Arial", 10),
            fg="#666666"
        ).pack(pady=5)

        self.create_button(
            self.panel,
            "Register as User",
            lambda: self.create_register("user"),
            False
        ).pack(pady=5)

        self.create_button(
            self.panel,
            "Register as Admin",
            lambda: self.create_register("admin"),
            False
        ).pack(pady=5)

        self.email.focus_set()

    def login(self):
        email = self.email.get().strip()
        password = self.password.get()

        if not email or not password:
            messagebox.showwarning(
                "Warning", "Please fill all fields"
            )
            return

        user = login_user(email, password)

        if user:
            user_id, name, role = user

            if role == "admin":
                from admin_dashboard import AdminDashboard
                dashboard_class = AdminDashboard
            else:
                from dashboard import EcoDashboard
                dashboard_class = EcoDashboard

            self.root.destroy()
            new_root = tk.Tk()

            dashboard_class(new_root, (user_id, name))
            new_root.mainloop()

        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid email or password"
            )

    def create_register(self, role):
        self.registration_role = role

        title = (
            "Admin Registration"
            if role == "admin"
            else "User Registration"
        )

        self.create_panel(
            title,
            "Create your EcoTrail account"
        )

        self.name = self.create_entry("Full Name")
        self.reg_email = self.create_entry("Email Address")
        self.reg_password = self.create_entry("Password", "*")

        self.create_button(
            self.panel,
            "Register",
            self.register
        ).pack(pady=(25, 10))

        self.create_button(
            self.panel,
            "Back to Login",
            self.create_login,
            False
        ).pack(pady=5)

        self.name.focus_set()

    def register(self):
        name = self.name.get().strip()
        email = self.reg_email.get().strip()
        password = self.reg_password.get()

        if not name or not email or not password:
            messagebox.showwarning(
                "Warning", "Please fill all fields"
            )
            return

        if "@" not in email or "." not in email:
            messagebox.showwarning(
                "Warning", "Enter a valid email"
            )
            return

        if len(password) < 6:
            messagebox.showwarning(
                "Warning",
                "Password must be at least 6 characters"
            )
            return

        result = register_user(
            name,
            email,
            password,
            self.registration_role
        )

        if result:
            messagebox.showinfo(
                "Success",
                "Registration Successful!"
            )
            self.create_login()
        else:
            messagebox.showerror(
                "Error",
                "Email already exists"
            )
