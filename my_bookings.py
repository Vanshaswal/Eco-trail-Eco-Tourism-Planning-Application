
import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db


class MyBookings:

    def __init__(self, root, user_id):
        self.root = root
        self.user_id = user_id

        self.root.title("EcoTrail - My Bookings")
        self.root.geometry("950x550")
        self.root.minsize(750, 450)
        self.root.configure(bg="#EAF5EA")

        self.create_page()
        self.load_bookings()

    def create_page(self):

        # Main heading
        tk.Label(
            self.root,
            text="🌿 My Tour Bookings",
            font=("Arial", 24, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(25, 5))

        tk.Label(
            self.root,
            text="View your booked tours and their status",
            font=("Arial", 12),
            bg="#EAF5EA",
            fg="#666666"
        ).pack(pady=(0, 20))

        # White content panel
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

        self.count_label = tk.Label(
            panel,
            text="Total Bookings: 0",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#246B3C",
            anchor="w"
        )
        self.count_label.pack(
            fill="x",
            pady=(0, 15)
        )

        # Table style
        style = ttk.Style()
        style.configure(
            "Eco.Treeview",
            font=("Arial", 11),
            rowheight=34,
            background="white",
            foreground="#333333",
            fieldbackground="white"
        )

        style.configure(
            "Eco.Treeview.Heading",
            font=("Arial", 11, "bold"),
            background="#DDF0E0",
            foreground="#246B3C"
        )

        style.map(
            "Eco.Treeview",
            background=[("selected", "#287A45")],
            foreground=[("selected", "white")]
        )

        # Table container
        table_frame = tk.Frame(panel, bg="white")
        table_frame.pack(
            fill="both",
            expand=True
        )

        columns = (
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
            style="Eco.Treeview",
            selectmode="browse"
        )

        widths = {
            "Destination": 210,
            "Travel Date": 150,
            "People": 100,
            "Total Cost": 160,
            "Status": 140
        }

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(
                col,
                width=widths[col],
                minwidth=90,
                anchor="center"
            )

        self.table.column(
            "Destination",
            anchor="w"
        )

        # Alternate row colors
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

        vertical_scroll.pack(
            side="right",
            fill="y"
        )

        horizontal_scroll.pack(
            side="bottom",
            fill="x"
        )

        self.table.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Refresh button
        refresh_button = tk.Button(
            panel,
            text="Refresh Bookings",
            font=("Arial", 11, "bold"),
            bg="#287A45",
            fg="white",
            activebackground="#1B5E32",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            width=22,
            pady=9,
            command=self.load_bookings
        )
        refresh_button.pack(pady=(20, 0))

        refresh_button.bind(
            "<Enter>",
            lambda event: refresh_button.config(
                bg="#1B5E32"
            )
        )

        refresh_button.bind(
            "<Leave>",
            lambda event: refresh_button.config(
                bg="#287A45"
            )
        )

    def load_bookings(self):

        # Clear old records before refreshing
        for item in self.table.get_children():
            self.table.delete(item)

        conn = None

        try:
            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    d.destination_name,
                    b.travel_date,
                    b.number_of_people,
                    b.total_cost,
                    b.booking_status
                FROM bookings b
                JOIN destinations d
                    ON b.destination_id = d.destination_id
                WHERE b.user_id = ?
                ORDER BY b.booking_id DESC
            """, (self.user_id,))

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

        # Display bookings
        for index, record in enumerate(records):
            destination, travel_date, people, cost, status = record

            formatted_cost = f"₹{float(cost):,.2f}"

            self.table.insert(
                "",
                "end",
                values=(
                    destination,
                    travel_date,
                    people,
                    formatted_cost,
                    status
                ),
                tags=("even" if index % 2 == 0 else "odd",)
            )

        self.count_label.config(
            text=f"Total Bookings: {len(records)}"
        )
