
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, date
from database import (
    get_destinations,
    get_destination_details,
    connect_db
)


class BookingPage:

    def __init__(self, root, user):
        self.root = root
        self.user_id, self.name = user

        self.root.title("EcoTrail - Tour Booking")
        self.root.geometry("650x650")
        self.root.minsize(550, 600)
        self.root.configure(bg="#EAF5EA")

        self.cost_per_person = 0

        self.destinations = get_destinations()
        self.destination_map = {
            f"{d[1]} - {d[2]}": d[0]
            for d in self.destinations
        }

        self.create_booking_page()

    def create_booking_page(self):

        container = tk.Frame(
            self.root,
            bg="#EAF5EA"
        )
        container.pack(expand=True, padx=25, pady=20)

        tk.Label(
            container,
            text="🌿 Book Your Eco-Tour",
            font=("Arial", 24, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(0, 5))

        tk.Label(
            container,
            text="Plan your journey with EcoTrail",
            font=("Arial", 12),
            bg="#EAF5EA",
            fg="#666666"
        ).pack(pady=(0, 20))

        panel = tk.Frame(
            container,
            bg="white",
            padx=40,
            pady=25,
            highlightbackground="#CDE5D0",
            highlightthickness=1
        )
        panel.pack()

        self.create_label(panel, "Select Destination")

        self.destination_box = ttk.Combobox(
            panel,
            values=list(self.destination_map.keys()),
            state="readonly",
            width=35,
            font=("Arial", 11)
        )
        self.destination_box.pack(pady=(5, 15), ipady=5)

        self.destination_box.bind(
            "<<ComboboxSelected>>",
            self.update_cost
        )

        self.create_label(panel, "Travel Date (YYYY-MM-DD)")

        self.date_entry = tk.Entry(
            panel,
            width=37,
            font=("Arial", 12),
            bg="#F7FBF7",
            relief="solid",
            bd=1
        )
        self.date_entry.pack(pady=(5, 15), ipady=7)

        self.create_label(panel, "Number of People")

        self.people_entry = tk.Entry(
            panel,
            width=37,
            font=("Arial", 12),
            bg="#F7FBF7",
            relief="solid",
            bd=1
        )
        self.people_entry.pack(pady=(5, 15), ipady=7)

        self.people_entry.bind(
            "<KeyRelease>",
            self.calculate_cost
        )

        self.cost_label = tk.Label(
            panel,
            text="Estimated Cost: ₹0.00",
            font=("Arial", 14, "bold"),
            bg="#DDF0E0",
            fg="#246B3C",
            width=35,
            pady=15
        )
        self.cost_label.pack(pady=(10, 20))

        self.book_button = tk.Button(
            panel,
            text="Confirm Booking",
            command=self.book_tour,
            bg="#287A45",
            fg="white",
            activebackground="#1B5E32",
            activeforeground="white",
            font=("Arial", 12, "bold"),
            relief="flat",
            cursor="hand2",
            width=28,
            pady=10
        )
        self.book_button.pack(pady=(0, 5))

        self.book_button.bind(
            "<Enter>",
            lambda event: self.book_button.config(
                bg="#1B5E32"
            )
        )
        self.book_button.bind(
            "<Leave>",
            lambda event: self.book_button.config(
                bg="#287A45"
            )
        )

    def create_label(self, parent, text):
        tk.Label(
            parent,
            text=text,
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#246B3C"
        ).pack(anchor="w")

    def update_cost(self, event=None):
        selected = self.destination_box.get()

        if not selected:
            self.cost_per_person = 0
            self.calculate_cost()
            return

        destination_id = self.destination_map[selected]
        details = get_destination_details(destination_id)

        if details is None:
            self.cost_per_person = 0
            messagebox.showerror(
                "Error",
                "Destination not found.",
                parent=self.root
            )
            return

        self.cost_per_person = float(details[4])
        self.calculate_cost()

    def calculate_cost(self, event=None):
        people_text = self.people_entry.get().strip()

        if not people_text:
            self.cost_label.config(
                text=(
                    f"Cost per Person: "
                    f"₹{self.cost_per_person:,.2f}"
                )
            )
            return

        try:
            people = int(people_text)

            if people <= 0:
                raise ValueError

            total = self.cost_per_person * people

            self.cost_label.config(
                text=(
                    f"Total Cost for {people} "
                    f"People: ₹{total:,.2f}"
                )
            )

        except ValueError:
            self.cost_label.config(
                text="Enter a valid number of people"
            )

    def book_tour(self):
        selected = self.destination_box.get()
        travel_date = self.date_entry.get().strip()
        people_text = self.people_entry.get().strip()

        if not selected:
            messagebox.showwarning(
                "Missing Destination",
                "Please select a destination.",
                parent=self.root
            )
            return

        try:
            selected_date = datetime.strptime(
                travel_date,
                "%Y-%m-%d"
            ).date()

            if selected_date < date.today():
                messagebox.showwarning(
                    "Invalid Date",
                    "Travel date cannot be in the past.",
                    parent=self.root
                )
                return

        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Enter date in YYYY-MM-DD format.",
                parent=self.root
            )
            return

        try:
            people = int(people_text)

            if people < 1:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid People Count",
                "Enter a valid number of people.",
                parent=self.root
            )
            return

        destination_id = self.destination_map[selected]

        # Retrieve current destination cost
        details = get_destination_details(destination_id)

        if details is None:
            messagebox.showerror(
                "Error",
                "Destination not found.",
                parent=self.root
            )
            return

        self.cost_per_person = float(details[4])
        total = self.cost_per_person * people

        conn = None

        try:
            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO bookings
                (
                    user_id,
                    destination_id,
                    travel_date,
                    number_of_people,
                    total_cost
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                self.user_id,
                destination_id,
                selected_date.isoformat(),
                people,
                total
            ))

            conn.commit()

        except Exception as error:
            messagebox.showerror(
                "Booking Error",
                f"Unable to save booking:\n{error}",
                parent=self.root
            )
            return

        finally:
            if conn is not None:
                conn.close()

        messagebox.showinfo(
            "Booking Successful",
            "Your tour booking has been saved!",
            parent=self.root
        )

        self.root.destroy()
