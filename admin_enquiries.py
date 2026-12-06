
import tkinter as tk
from tkinter import ttk, messagebox
from database import get_admin_enquiries, update_enquiry_response


class AdminEnquiries:

    def __init__(self, root, admin_id):
        self.root = root
        self.admin_id = admin_id

        self.root.title("EcoTrail - User Enquiries")
        self.root.geometry("1000x600")
        self.root.minsize(750, 450)
        self.root.configure(bg="#EAF5EA")

        self.create_page()
        self.load_enquiries()

    def create_button(self, parent, text, command):
        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 11, "bold"),
            bg="#287A45",
            fg="white",
            activebackground="#1B5E32",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            padx=20,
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

    def create_page(self):

        # Heading
        tk.Label(
            self.root,
            text="🌿 User Tour Enquiries",
            font=("Arial", 24, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(25, 5))

        tk.Label(
            self.root,
            text="View and respond to customer enquiries",
            font=("Arial", 12),
            bg="#EAF5EA",
            fg="#666666"
        ).pack(pady=(0, 20))

        # Main white panel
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
            text="Total Enquiries: 0",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#246B3C",
            anchor="w"
        )
        self.count_label.pack(fill="x", pady=(0, 15))

        # Table style
        style = ttk.Style()

        style.configure(
            "AdminEnquiries.Treeview",
            font=("Arial", 11),
            rowheight=34,
            background="white",
            foreground="#333333",
            fieldbackground="white"
        )

        style.configure(
            "AdminEnquiries.Treeview.Heading",
            font=("Arial", 11, "bold"),
            background="#DDF0E0",
            foreground="#246B3C"
        )

        style.map(
            "AdminEnquiries.Treeview",
            background=[("selected", "#287A45")],
            foreground=[("selected", "white")]
        )

        # Table container
        table_frame = tk.Frame(panel, bg="white")
        table_frame.pack(fill="both", expand=True)

        columns = (
            "ID",
            "User",
            "Destination",
            "Message",
            "Status"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            style="AdminEnquiries.Treeview",
            selectmode="browse"
        )

        widths = {
            "ID": 70,
            "User": 150,
            "Destination": 180,
            "Message": 350,
            "Status": 130
        }

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(
                col,
                width=widths[col],
                minwidth=70,
                anchor="w"
            )

        self.table.column("ID", anchor="center")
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

        # Double click an enquiry
        self.table.bind(
            "<Double-Button-1>",
            lambda event: self.reply_enquiry()
        )

        tk.Label(
            panel,
            text="Select an enquiry to reply, or double-click it.",
            font=("Arial", 10),
            bg="white",
            fg="#777777"
        ).pack(pady=(10, 5))

        # Action buttons
        buttons = tk.Frame(panel, bg="white")
        buttons.pack(pady=(10, 0))

        self.create_button(
            buttons,
            "Reply to Enquiry",
            self.reply_enquiry
        ).pack(side="left", padx=8)

        self.create_button(
            buttons,
            "Refresh",
            self.load_enquiries
        ).pack(side="left", padx=8)

    def load_enquiries(self):

        # Clear previous records
        for item in self.table.get_children():
            self.table.delete(item)

        try:
            enquiries = get_admin_enquiries(self.admin_id)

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
            self.table.insert(
                "",
                "end",
                values=enquiry,
                tags=("even" if index % 2 == 0 else "odd",)
            )

        self.count_label.config(
            text=f"Total Enquiries: {len(enquiries)}"
        )

    def reply_enquiry(self):

        selected = self.table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select an enquiry first.",
                parent=self.root
            )
            return

        values = self.table.item(
            selected[0],
            "values"
        )

        enquiry_id, user, destination, message, status = values

        # Reply window
        reply_window = tk.Toplevel(self.root)
        reply_window.title("EcoTrail - Reply to Enquiry")
        reply_window.geometry("550x550")
        reply_window.minsize(450, 450)
        reply_window.configure(bg="#EAF5EA")

        tk.Label(
            reply_window,
            text="🌿 Reply to Enquiry",
            font=("Arial", 21, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(20, 15))

        panel = tk.Frame(
            reply_window,
            bg="white",
            padx=25,
            pady=20,
            highlightbackground="#CDE5D0",
            highlightthickness=1
        )
        panel.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(0, 20)
        )

        tk.Label(
            panel,
            text=f"User: {user}",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#246B3C"
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
            panel,
            text=f"Destination: {destination}",
            font=("Arial", 11),
            bg="white",
            fg="#555555",
            wraplength=430,
            justify="left"
        ).pack(anchor="w", pady=(0, 12))

        tk.Label(
            panel,
            text="Customer Message:",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#246B3C"
        ).pack(anchor="w")

        # Read-only message box
        message_box = tk.Text(
            panel,
            height=4,
            font=("Arial", 11),
            bg="#F7FBF7",
            wrap="word",
            relief="solid",
            bd=1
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
            text="Write Your Reply:",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#246B3C"
        ).pack(anchor="w")

        reply_box = tk.Text(
            panel,
            height=5,
            font=("Arial", 11),
            bg="#F7FBF7",
            wrap="word",
            relief="solid",
            bd=1
        )
        reply_box.pack(
            fill="both",
            expand=True,
            pady=(5, 15)
        )

        def send_reply():

            response = reply_box.get(
                "1.0",
                tk.END
            ).strip()

            if not response:
                messagebox.showwarning(
                    "Missing Reply",
                    "Please write a reply.",
                    parent=reply_window
                )
                return

            try:
                update_enquiry_response(
                    enquiry_id,
                    response
                )

                messagebox.showinfo(
                    "Success",
                    "Your reply has been saved!",
                    parent=reply_window
                )

                reply_window.destroy()
                self.load_enquiries()

            except Exception as error:
                messagebox.showerror(
                    "Error",
                    f"Unable to send reply:\n{error}",
                    parent=reply_window
                )

        self.create_button(
            panel,
            "Send Reply",
            send_reply
        ).pack(fill="x")

        reply_box.focus_set()
