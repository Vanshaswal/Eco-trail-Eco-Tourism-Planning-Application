
import tkinter as tk
from tkinter import messagebox


class AdminDashboard:

    def __init__(self, root, user):
        self.root = root
        self.user_id, self.name = user

        self.root.title("EcoTrail - Admin Dashboard")
        self.root.geometry("800x600")
        self.root.minsize(600, 500)
        self.root.configure(bg="#EAF5EA")

        self.create_dashboard()

    def create_button(self, parent, text, command,
                      bg="#287A45", hover="#1B5E32"):

        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 12, "bold"),
            bg=bg,
            fg="white",
            activebackground=hover,
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            width=28,
            pady=10
        )

        button.bind(
            "<Enter>",
            lambda event: button.config(bg=hover)
        )

        button.bind(
            "<Leave>",
            lambda event: button.config(bg=bg)
        )

        return button

    def create_dashboard(self):

        # Main centered container
        container = tk.Frame(
            self.root,
            bg="#EAF5EA"
        )
        container.pack(expand=True)

        # Heading
        tk.Label(
            container,
            text="🌿 EcoTrail",
            font=("Arial", 29, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(0, 5))

        tk.Label(
            container,
            text="Admin Management Panel",
            font=("Arial", 13),
            bg="#EAF5EA",
            fg="#666666"
        ).pack(pady=(0, 20))

        # White admin panel
        panel = tk.Frame(
            container,
            bg="white",
            padx=50,
            pady=30,
            highlightbackground="#CDE5D0",
            highlightthickness=1
        )
        panel.pack()

        # Welcome message
        tk.Label(
            panel,
            text=f"Welcome, {self.name}!",
            font=("Arial", 20, "bold"),
            bg="white",
            fg="#246B3C"
        ).pack(pady=(0, 10))

        tk.Label(
            panel,
            text="Manage your EcoTrail activities",
            font=("Arial", 11),
            bg="white",
            fg="#777777"
        ).pack(pady=(0, 20))

        # Manage Destinations
        self.create_button(
            panel,
            "Manage Destinations",
            self.manage_destinations
        ).pack(pady=8)

        # View Bookings
        self.create_button(
            panel,
            "View All Bookings",
            self.view_bookings
        ).pack(pady=8)

        # View User Enquiries
        self.create_button(
            panel,
            "View User Enquiries",
            self.view_enquiries
        ).pack(pady=8)

        # Logout
        self.create_button(
            panel,
            "Logout",
            self.logout,
            bg="#D9534F",
            hover="#B63C38"
        ).pack(pady=(22, 5))

    # Manage Destinations
    def manage_destinations(self):
        from admin_destinations import AdminDestinations

        window = tk.Toplevel(self.root)
        AdminDestinations(window, self.user_id)

    # View Bookings
    def view_bookings(self):
        from admin_bookings import AdminBookings

        window = tk.Toplevel(self.root)
        AdminBookings(window)

    # View User Enquiries
    def view_enquiries(self):
        from admin_enquiries import AdminEnquiries

        window = tk.Toplevel(self.root)
        AdminEnquiries(window, self.user_id)

    # Logout
    def logout(self):
        if messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?",
            parent=self.root
        ):
            self.root.destroy()

            from login import EcoTrailLogin

            new_root = tk.Tk()
            EcoTrailLogin(new_root)
            new_root.mainloop()
