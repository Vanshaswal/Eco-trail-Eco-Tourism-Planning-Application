
import tkinter as tk
from tkinter import ttk, messagebox
from database import get_user_enquiries


class MyEnquiries:

    def __init__(self, root, user_id):
        self.root = root
        self.user_id = user_id

        self.root.title("EcoTrail - My Enquiries")
        self.root.geometry("950x550")
        self.root.minsize(750, 450)
        self.root.configure(bg="#EAF5EA")

        self.create_page()
        self.load_enquiries()

    def create_page(self):

        tk.Label(
            self.root,
            text="🌿 My Tour Enquiries",
            font=("Arial", 24, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(25, 5))

        tk.Label(
            self.root,
            text="View your messages and admin responses",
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

        # Enquiry count
        self.count_label = tk.Label(
            panel,
            text="Total Enquiries: 0",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#246B3C",
            anchor="w"
        )
        self.count_label.pack(fill="x", pady=(0, 12))

        # Table appearance
        style = ttk.Style()

        style.configure(
            "Enquiry.Treeview",
            font=("Arial", 11),
            rowheight=34,
            background="white",
            foreground="#333333",
            fieldbackground="white"
        )

        style.configure(
            "Enquiry.Treeview.Heading",
            font=("Arial", 11, "bold"),
            background="#DDF0E0",
            foreground="#246B3C"
        )

        style.map(
            "Enquiry.Treeview",
            background=[("selected", "#287A45")],
            foreground=[("selected", "white")]
        )

        # Table frame
        table_frame = tk.Frame(panel, bg="white")
        table_frame.pack(fill="both", expand=True)

        columns = (
            "Destination",
            "My Message",
            "Admin Reply",
            "Status"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            style="Enquiry.Treeview",
            selectmode="browse"
        )

        widths = {
            "Destination": 160,
            "My Message": 260,
            "Admin Reply": 300,
            "Status": 130
        }

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(
                col,
                width=widths[col],
                minwidth=100,
                anchor="w"
            )

        self.table.column("Status", anchor="center")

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

        # Open full message on double-click
        self.table.bind(
            "<Double-Button-1>",
            self.view_enquiry
        )

        tk.Label(
            panel,
            text="Double-click an enquiry to read the full message.",
            font=("Arial", 10),
            bg="white",
            fg="#777777"
        ).pack(pady=(10, 5))

        # Refresh button
        refresh_button = tk.Button(
            panel,
            text="Refresh Enquiries",
            font=("Arial", 11, "bold"),
            bg="#287A45",
            fg="white",
            activebackground="#1B5E32",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            width=22,
            pady=9,
            command=self.load_enquiries
        )
        refresh_button.pack(pady=(5, 0))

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

    def load_enquiries(self):

        # Clear existing records
        for item in self.table.get_children():
            self.table.delete(item)

        try:
            enquiries = get_user_enquiries(self.user_id)

        except Exception as error:
            self.count_label.config(
                text="Unable to load enquiries"
            )

            messagebox.showerror(
                "Database Error",
                f"Unable to load enquiries:\n{error}",
                parent=self.root
            )
            return

        for index, enquiry in enumerate(enquiries):

            destination, message, reply, status = enquiry

            self.table.insert(
                "",
                "end",
                values=(
                    destination,
                    message,
                    reply if reply else "Waiting for admin reply",
                    status
                ),
                tags=("even" if index % 2 == 0 else "odd",)
            )

        self.count_label.config(
            text=f"Total Enquiries: {len(enquiries)}"
        )

    def view_enquiry(self, event=None):

        selection = self.table.selection()

        if not selection:
            return

        values = self.table.item(
            selection[0],
            "values"
        )

        destination, message, reply, status = values

        details_window = tk.Toplevel(self.root)
        details_window.title("EcoTrail - Enquiry Details")
        details_window.geometry("550x450")
        details_window.minsize(450, 350)
        details_window.configure(bg="#EAF5EA")

        tk.Label(
            details_window,
            text="🌿 Enquiry Details",
            font=("Arial", 20, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(20, 15))

        panel = tk.Frame(
            details_window,
            bg="white",
            padx=20,
            pady=15,
            highlightbackground="#CDE5D0",
            highlightthickness=1
        )
        panel.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 20)
        )

        tk.Label(
            panel,
            text=f"Destination: {destination}",
            font=("Arial", 13, "bold"),
            bg="white",
            fg="#246B3C",
            wraplength=440
        ).pack(anchor="w", pady=(0, 10))

        tk.Label(
            panel,
            text=f"Status: {status}",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#555555"
        ).pack(anchor="w", pady=(0, 15))

        tk.Label(
            panel,
            text="Your Message:",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#246B3C"
        ).pack(anchor="w")

        message_box = tk.Text(
            panel,
            height=4,
            font=("Arial", 11),
            bg="#F7FBF7",
            wrap="word",
            relief="flat"
        )
        message_box.pack(
            fill="both",
            expand=True,
            pady=(5, 12)
        )
        message_box.insert("1.0", message)
        message_box.config(state="disabled")

        tk.Label(
            panel,
            text="Admin Reply:",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#246B3C"
        ).pack(anchor="w")

        reply_box = tk.Text(
            panel,
            height=4,
            font=("Arial", 11),
            bg="#F7FBF7",
            wrap="word",
            relief="flat"
        )
        reply_box.pack(
            fill="both",
            expand=True,
            pady=(5, 10)
        )
        reply_box.insert("1.0", reply)
        reply_box.config(state="disabled")

        tk.Button(
            panel,
            text="Close",
            command=details_window.destroy,
            font=("Arial", 11, "bold"),
            bg="#287A45",
            fg="white",
            relief="flat",
            cursor="hand2",
            width=18,
            pady=7
        ).pack(pady=(5, 0))
