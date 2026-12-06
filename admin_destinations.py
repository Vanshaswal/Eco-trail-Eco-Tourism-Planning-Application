
import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db


class AdminDestinations:

    def __init__(self, root, admin_id):
        self.root = root
        self.admin_id = admin_id

        self.root.title("EcoTrail - Manage Destinations")
        self.root.geometry("1000x750")
        self.root.minsize(780, 650)
        self.root.configure(bg="#EAF5EA")

        self.create_page()
        self.load_destinations()

    def create_label(self, parent, text, row):
        tk.Label(
            parent,
            text=text,
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#246B3C",
            anchor="w"
        ).grid(
            row=row,
            column=0,
            padx=(10, 15),
            pady=8,
            sticky="w"
        )

    def create_entry(self, parent, row):
        entry = tk.Entry(
            parent,
            font=("Arial", 11),
            bg="#F7FBF7",
            fg="#333333",
            relief="solid",
            bd=1
        )
        entry.grid(
            row=row,
            column=1,
            padx=10,
            pady=8,
            ipady=6,
            sticky="ew"
        )
        return entry

    def create_button(self, parent, text, command, bg="#287A45"):
        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 11, "bold"),
            bg=bg,
            fg="white",
            activebackground="#1B5E32",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=8
        )

        hover = "#B63C38" if bg == "#D9534F" else "#1B5E32"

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

        tk.Label(
            self.root,
            text="🌿 Manage Eco-Tourism Destinations",
            font=("Arial", 23, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(20, 5))

        tk.Label(
            self.root,
            text="Add, update, and manage your destinations",
            font=("Arial", 12),
            bg="#EAF5EA",
            fg="#666666"
        ).pack(pady=(0, 15))

        # Main container
        container = tk.Frame(
            self.root,
            bg="#EAF5EA"
        )
        container.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(0, 20)
        )

        # Destination form panel
        form_panel = tk.Frame(
            container,
            bg="white",
            padx=25,
            pady=15,
            highlightbackground="#CDE5D0",
            highlightthickness=1
        )
        form_panel.pack(
            fill="x",
            pady=(0, 15)
        )

        tk.Label(
            form_panel,
            text="Destination Information",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#246B3C"
        ).pack(anchor="w", pady=(0, 10))

        form = tk.Frame(
            form_panel,
            bg="white"
        )
        form.pack(fill="x")

        form.columnconfigure(1, weight=1)

        self.create_label(form, "Destination Name", 0)
        self.name_entry = self.create_entry(form, 0)

        self.create_label(form, "Location", 1)
        self.location_entry = self.create_entry(form, 1)

        self.create_label(form, "Description", 2)
        self.description_entry = self.create_entry(form, 2)

        self.create_label(form, "Attractions", 3)
        self.attractions_entry = self.create_entry(form, 3)

        self.create_label(form, "Estimated Cost (₹)", 4)
        self.cost_entry = self.create_entry(form, 4)

        # Action buttons
        buttons = tk.Frame(
            form_panel,
            bg="white"
        )
        buttons.pack(pady=(15, 5))

        self.create_button(
            buttons,
            "Add Destination",
            self.add_destination
        ).pack(side="left", padx=5)

        self.create_button(
            buttons,
            "Update Destination",
            self.update_destination
        ).pack(side="left", padx=5)

        self.create_button(
            buttons,
            "Delete Destination",
            self.delete_destination,
            bg="#D9534F"
        ).pack(side="left", padx=5)

        self.create_button(
            buttons,
            "Clear Fields",
            self.clear_fields,
            bg="#607D6A"
        ).pack(side="left", padx=5)

        # Table panel
        table_panel = tk.Frame(
            container,
            bg="white",
            padx=20,
            pady=15,
            highlightbackground="#CDE5D0",
            highlightthickness=1
        )
        table_panel.pack(
            fill="both",
            expand=True
        )

        tk.Label(
            table_panel,
            text="My Destinations",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#246B3C"
        ).pack(anchor="w", pady=(0, 10))

        self.count_label = tk.Label(
            table_panel,
            text="Total Destinations: 0",
            font=("Arial", 10),
            bg="white",
            fg="#666666"
        )
        self.count_label.pack(anchor="w", pady=(0, 10))

        # Table styling
        style = ttk.Style()

        style.configure(
            "AdminDest.Treeview",
            font=("Arial", 11),
            rowheight=30,
            background="white",
            foreground="#333333",
            fieldbackground="white"
        )

        style.configure(
            "AdminDest.Treeview.Heading",
            font=("Arial", 11, "bold"),
            background="#DDF0E0",
            foreground="#246B3C"
        )

        style.map(
            "AdminDest.Treeview",
            background=[("selected", "#287A45")],
            foreground=[("selected", "white")]
        )

        table_frame = tk.Frame(table_panel, bg="white")
        table_frame.pack(fill="both", expand=True)

        columns = ("ID", "Name", "Location", "Cost")

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            style="AdminDest.Treeview",
            selectmode="browse"
        )

        widths = {
            "ID": 70,
            "Name": 250,
            "Location": 230,
            "Cost": 150
        }

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(
                col,
                width=widths[col],
                minwidth=70,
                anchor="center"
            )

        self.table.column("Name", anchor="w")
        self.table.column("Location", anchor="w")

        self.table.tag_configure(
            "even",
            background="#FFFFFF"
        )
        self.table.tag_configure(
            "odd",
            background="#F1F8F2"
        )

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

        self.table.bind(
            "<<TreeviewSelect>>",
            self.select_destination
        )

    def get_form_data(self):
        name = self.name_entry.get().strip()
        location = self.location_entry.get().strip()
        description = self.description_entry.get().strip()
        attractions = self.attractions_entry.get().strip()

        try:
            cost = float(self.cost_entry.get())
        except ValueError:
            raise ValueError("Enter a valid estimated cost.")

        if not all([name, location, description, attractions]):
            raise ValueError("Please fill all destination fields.")

        if not (0 <= cost < float("inf")):
            raise ValueError("Cost must be a valid non-negative number.")

        return name, location, description, attractions, cost

    def load_destinations(self):

        for item in self.table.get_children():
            self.table.delete(item)

        conn = None

        try:
            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT destination_id,
                       destination_name,
                       location,
                       estimated_cost
                FROM destinations
                WHERE admin_id = ?
                ORDER BY destination_id DESC
            """, (self.admin_id,))

            records = cursor.fetchall()

        except Exception as error:
            self.count_label.config(text="Unable to load destinations")
            messagebox.showerror(
                "Database Error",
                f"Unable to load destinations:\n{error}",
                parent=self.root
            )
            return

        finally:
            if conn is not None:
                conn.close()

        for index, row in enumerate(records):
            destination_id, name, location, cost = row

            self.table.insert(
                "",
                "end",
                values=(
                    destination_id,
                    name,
                    location,
                    f"₹{float(cost):,.2f}"
                ),
                tags=("even" if index % 2 == 0 else "odd",)
            )

        self.count_label.config(
            text=f"Total Destinations: {len(records)}"
        )

    def add_destination(self):
        try:
            name, location, description, attractions, cost = (
                self.get_form_data()
            )
        except ValueError as error:
            messagebox.showerror(
                "Invalid Details",
                str(error),
                parent=self.root
            )
            return

        conn = None

        try:
            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO destinations
                (
                    destination_name,
                    location,
                    description,
                    attractions,
                    estimated_cost,
                    admin_id
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                name,
                location,
                description,
                attractions,
                cost,
                self.admin_id
            ))

            conn.commit()

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Unable to add destination:\n{error}",
                parent=self.root
            )
            return

        finally:
            if conn is not None:
                conn.close()

        self.load_destinations()
        self.clear_fields()

        messagebox.showinfo(
            "Success",
            "Destination added successfully!",
            parent=self.root
        )

    def select_destination(self, event=None):
        selected = self.table.selection()

        if not selected:
            return

        values = self.table.item(selected[0], "values")
        destination_id = values[0]

        conn = None

        try:
            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT destination_name,
                       location,
                       description,
                       attractions,
                       estimated_cost
                FROM destinations
                WHERE destination_id = ?
                  AND admin_id = ?
            """, (destination_id, self.admin_id))

            details = cursor.fetchone()

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Unable to load destination:\n{error}",
                parent=self.root
            )
            return

        finally:
            if conn is not None:
                conn.close()

        if details is None:
            messagebox.showwarning(
                "Not Found",
                "This destination is no longer available.",
                parent=self.root
            )
            return

        self.clear_fields()

        entries = [
            self.name_entry,
            self.location_entry,
            self.description_entry,
            self.attractions_entry,
            self.cost_entry
        ]

        for entry, value in zip(entries, details):
            entry.insert(0, str(value))

    def update_destination(self):
        selected = self.table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a destination first.",
                parent=self.root
            )
            return

        destination_id = self.table.item(
            selected[0], "values"
        )[0]

        try:
            name, location, description, attractions, cost = (
                self.get_form_data()
            )
        except ValueError as error:
            messagebox.showerror(
                "Invalid Details",
                str(error),
                parent=self.root
            )
            return

        conn = None

        try:
            conn = connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                UPDATE destinations
                SET destination_name = ?,
                    location = ?,
                    description = ?,
                    attractions = ?,
                    estimated_cost = ?
                WHERE destination_id = ?
                  AND admin_id = ?
            """, (
                name,
                location,
                description,
                attractions,
                cost,
                destination_id,
                self.admin_id
            ))

            if cursor.rowcount == 0:
                messagebox.showwarning(
                    "Not Updated",
                    "Destination not found or access denied.",
                    parent=self.root
                )
                return

            conn.commit()

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                f"Unable to update destination:\n{error}",
                parent=self.root
            )
            return

        finally:
            if conn is not None:
                conn.close()

        self.load_destinations()
        self.clear_fields()

        messagebox.showinfo(
            "Success",
            "Destination updated successfully!",
            parent=self.root
        )

    def delete_destination(self):
        selected = self.table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a destination first.",
                parent=self.root
            )
            return

        destination_id = self.table.item(
            selected[0], "values"
        )[0]

        if not messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this destination?",
            parent=self.root
        ):
            return

        conn = None

        try:
            conn = connect_db()
            cursor = conn.cursor()

            # Avoid deleting destinations with related records
            cursor.execute("""
                SELECT
                    (SELECT COUNT(*)
                     FROM bookings
                     WHERE destination_id = ?)
                  + (SELECT COUNT(*)
                     FROM tour_enquiries
                     WHERE destination_id = ?)
            """, (destination_id, destination_id))

            if cursor.fetchone()[0] > 0:
                messagebox.showwarning(
                    "Cannot Delete",
                    "This destination has bookings or enquiries "
                    "and cannot be deleted.",
                    parent=self.root
                )
                return

            cursor.execute("""
                DELETE FROM destinations
                WHERE destination_id = ?
                  AND admin_id = ?
            """, (destination_id, self.admin_id))

            if cursor.rowcount == 0:
                messagebox.showerror(
                    "Access Denied",
                    "You cannot delete this destination.",
                    parent=self.root
                )
                return

            conn.commit()

        except Exception as error:
            if conn is not None:
                conn.rollback()

            messagebox.showerror(
                "Database Error",
                f"Unable to delete destination:\n{error}",
                parent=self.root
            )
            return

        finally:
            if conn is not None:
                conn.close()

        self.load_destinations()
        self.clear_fields()

        messagebox.showinfo(
            "Success",
            "Destination deleted successfully!",
            parent=self.root
        )

    def clear_fields(self):
        for entry in [
            self.name_entry,
            self.location_entry,
            self.description_entry,
            self.attractions_entry,
            self.cost_entry
        ]:
            entry.delete(0, tk.END)
