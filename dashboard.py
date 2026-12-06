
import tkinter as tk
from tkinter import messagebox
from database import get_destinations


class EcoDashboard:

    def __init__(self, root, user):
        self.root = root
        self.user_id, self.name = user

        self.root.title("EcoTrail - User Dashboard")
        self.root.geometry("800x700")
        self.root.minsize(600, 650)
        self.root.configure(bg="#EAF5EA")

        self.create_dashboard()

    def create_button(self, parent, text, command,
                      bg="#287A45", hover="#1B5E32"):

        button = tk.Button(
            parent,
            text=text,
            font=("Arial", 12, "bold"),
            bg=bg,
            fg="white",
            activebackground=hover,
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            width=28,
            pady=9,
            command=command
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

        # Center the dashboard contents
        container = tk.Frame(
            self.root,
            bg="#EAF5EA"
        )
        container.pack(expand=True)

        # Project heading
        tk.Label(
            container,
            text="🌿 EcoTrail",
            font=("Arial", 29, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(0, 5))

        tk.Label(
            container,
            text="Explore Nature, Travel Responsibly",
            font=("Arial", 12),
            bg="#EAF5EA",
            fg="#666666"
        ).pack(pady=(0, 20))

        # White dashboard panel
        panel = tk.Frame(
            container,
            bg="white",
            padx=50,
            pady=25,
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
        ).pack(pady=(0, 15))

        # Destination count
        count = len(get_destinations())

        tk.Label(
            panel,
            text=f"🌍 Available Destinations: {count}",
            font=("Arial", 13, "bold"),
            bg="#DDF0E0",
            fg="#246B3C",
            width=32,
            pady=12
        ).pack(pady=(0, 20))

        # Dashboard buttons
        self.create_button(
            panel,
            "Explore Destinations",
            self.open_destinations
        ).pack(pady=5)

        self.create_button(
            panel,
            "Book a Tour",
            self.open_booking
        ).pack(pady=5)

        self.create_button(
            panel,
            "My Bookings",
            self.open_my_bookings
        ).pack(pady=5)

        self.create_button(
            panel,
            "My Enquiries",
            self.open_my_enquiries
        ).pack(pady=5)

        self.create_button(
            panel,
            "My Profile",
            self.open_profile
        ).pack(pady=5)

        # Logout button
        self.create_button(
            panel,
            "Logout",
            self.logout,
            bg="#D9534F",
            hover="#B63C38"
        ).pack(pady=(20, 5))

    # Explore Destinations
    def open_destinations(self):
        from destinations import DestinationPage

        window = tk.Toplevel(self.root)
        DestinationPage(window, self.user_id)

    # Book a Tour
    def open_booking(self):
        from booking import BookingPage

        window = tk.Toplevel(self.root)
        BookingPage(window, (self.user_id, self.name))

    # My Bookings
    def open_my_bookings(self):
        from my_bookings import MyBookings

        window = tk.Toplevel(self.root)
        MyBookings(window, self.user_id)

    # My Enquiries
    def open_my_enquiries(self):
        from my_enquiries import MyEnquiries

        window = tk.Toplevel(self.root)
        MyEnquiries(window, self.user_id)

    # My Profile
    def open_profile(self):
        from profile import UserProfile

        window = tk.Toplevel(self.root)
        UserProfile(window, self.user_id)

    # Logout
    def logout(self):
        if messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        ):
            self.root.destroy()

            from login import EcoTrailLogin

            new_root = tk.Tk()
            EcoTrailLogin(new_root)
            new_root.mainloop()
