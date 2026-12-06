
import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db


class AdminBookings:

    def __init__(self, root):
        self.root = root
        self.root.title("EcoTrail - Manage Bookings")
        self.root.geometry("1050x600")
        self.root.minsize(800, 500)
        self.root.configure(bg="#EAF5EA")

        self.create_page()
        self.load_bookings()

    def create_button(self, parent, text, command,
                      bg="#287A45", hover="#1B5E32"):

        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 11, "bold"),
            bg=bg,
            fg="white",
            activebackground=hover,
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=9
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

    def create_page(self):

        # Page heading
        tk.Label(
            self.root,
            text="🌿 Manage Tour Bookings",
            font=("Arial", 24, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(25, 5))

        tk.Label(
            self.root,
            text="View and manage customer tour bookings",
            font=("Arial", 12),
            bg="#EAF5EA",
            fg="#666666"
        ).pack(pady=(0, 20))

        # White panel
        panel = tk.Frame(
            self.root,
            bg="white",
            padx=20,
            pady=20,
            highlightbackground="#CDE5D0",
            highlightthickness=1
        )
        panel.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(0, 25)
        )

        # Booking count
        self.count_label = tk.Label(
            panel,
            text="Total Bookings: 0",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#246B3C",
            anchor="w"
        )
        self.count_label.pack(fill="x", pady=(0, 15))

        # Table style
        style = ttk.Style()

        style.configure(
            "AdminBookings.Treeview",
            font=("Arial", 11),
            rowheight=34,
            background="white",
            foreground="#333333",
            fieldbackground="white"
        )

        style.configure(
            "AdminBookings.Treeview.Heading",
            font=("Arial", 11, "bold"),
            background="#DDF0E0",
            foreground="#246B3C"
        )

        style.map(
            "AdminBookings.Treeview",
            background=[("selected", "#287A45")],
            foreground=[("selected", "white")]
        )

        # Table frame
        table_frame = tk.Frame(panel, bg="white")
        table_frame.pack(fill="both", expand=True)

        columns = (
            "Booking ID",
            "User",
            "Destination",
            "Travel Date",
            "People",
            "Total Cost",
            "Status"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            style="AdminBookings.Treeview",
            selectmode="browse"
        )

        widths = {
            "Booking ID": 100,
            "User": 160,
            "Destination": 190,
            "Travel Date": 130,
            "People": 90,
            "Total Cost": 140,
            "Status": 130
        }

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(
                col,
                width=widths[col],
                minwidth=80,
                anchor="center"
            )

        self.table.column("User", anchor="w")
        self.table.column("Destination", anchor="w")

        # Alternating row colors
        self.table.tag_configure(
            "even",
            background="#FFFFFF"
        )
        self.table.tag_configure(
            "odd",
            background="#F1F8F2"
        )

        # Scrollbars
        vertical_scroll = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        horizontal_scroll = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.table.xview
        )

        self.table.configure(
            yscrollcommand=vertical_scroll.set,
            xscrollcommand=horizontal_scroll.set
        )

        vertical_scroll.pack(side="right", fill="y")
        horizontal_scroll.pack(side="bottom", fill="x")

        self.table.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Action buttons
        buttons = tk.Frame(panel, bg="white")
        buttons.pack(pady=(20, 0))

        self.create_button(
            buttons,
            "Confirm Booking",
            lambda: self.update_status("Confirmed")
        ).pack(side="left", padx=8)

        self.create_button(
            buttons,
            "Cancel Booking",
            lambda: self.update_status("Cancelled"),
            bg="#D9534F",
            hover="#B63C38"
        ).pack(side="left", padx=8)

        self.create_button(
            buttons,
            "Refresh",
            self.load_bookings,
            bg="#607D6A",
            hover="#496651"
        ).pack(side="left", padx=8)

    def load_bookings(self):

        # Clear old records
        for item in self.table.get_children():
            self.table.delete(item)

        conn = None

        try:
            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    b.booking_id,
                    u.name,
                    d.destination_name,
                    b.travel_date,
                    b.number_of_people,
                    b.total_cost,
                    b.booking_status
                FROM bookings b
                JOIN users u
                    ON b.user_id = u.user_id
                JOIN destinations d
                    ON b.destination_id = d.destination_id
                ORDER BY b.booking_id DESC
            """)

            records = cursor.fetchall()

        except Exception as error:
            self.count_label.config(
                text="Unable to load bookings"
            )

            messagebox.showerror(
                "Database Error",
                f"Unable to load bookings:\n{error}",
                parent=self.root
            )
            return

        finally:
            if conn is not None:
                conn.close()

        # Insert records
        for index, record in enumerate(records):
            booking_id, user, destination, travel_date, people, cost, status = record

            self.table.insert(
                "",
                "end",
                values=(
                    booking_id,
                    user,
                    destination,
                    travel_date,
                    people,
                    f"₹{float(cost):,.2f}",
                    status
                ),
                tags=("even" if index % 2 == 0 else "odd",)
            )

        self.count_label.config(
            text=f"Total Bookings: {len(records)}"
        )

    def update_status(self, status):

        selected = self.table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a booking first.",
                parent=self.root
            )
            return

        values = self.table.item(
            selected[0], "values"
        )

        booking_id = values[0]

        # Ask for confirmation before cancellation
        if status == "Cancelled":
            confirm = messagebox.askyesno(
                "Cancel Booking",
                "Are you sure you want to cancel this booking?",
                parent=self.root
            )

            if not confirm:
                return

        conn = None

        try:
            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                UPDATE bookings
                SET booking_status = ?
                WHERE booking_id = ?
            """, (status, booking_id))

            if cursor.rowcount == 0:
                messagebox.showwarning(
                    "Not Found",
                    "Booking was not found.",
                    parent=self.root
                )
                return

            conn.commit()

        except Exception as error:
            if conn is not None:
                conn.rollback()

            messagebox.showerror(
                "Database Error",
                f"Unable to update booking:\n{error}",
                parent=self.root
            )
            return

        finally:
            if conn is not None:
                conn.close()

        self.load_bookings()

        messagebox.showinfo(
            "Success",
            f"Booking status changed to {status}.",
            parent=self.root
        )
