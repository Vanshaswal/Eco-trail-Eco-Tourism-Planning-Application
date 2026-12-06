
import tkinter as tk
from tkinter import messagebox
from database import get_destination_details, add_tour_enquiry


class DestinationDetails:

    def __init__(self, root, destination_id, user_id):
        self.root = root
        self.user_id = user_id
        self.destination_id = destination_id

        self.root.title("EcoTrail - Destination Details")
        self.root.geometry("700x650")
        self.root.minsize(550, 500)
        self.root.configure(bg="#EAF5EA")

        destination = get_destination_details(destination_id)

        if destination is None:
            messagebox.showerror(
                "Error",
                "Destination not found.",
                parent=self.root
            )
            self.root.destroy()
            return

        name, location, description, attractions, cost = destination

        self.create_page(
            name, location, description, attractions, cost
        )

    def create_page(self, name, location, description,
                    attractions, cost):

        # Main heading
        tk.Label(
            self.root,
            text="🌿 Destination Details",
            font=("Arial", 23, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(20, 15))

        # Main white panel
        outer = tk.Frame(
            self.root,
            bg="white",
            highlightbackground="#CDE5D0",
            highlightthickness=1
        )
        outer.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=(0, 20)
        )

        # Scrollable content
        canvas = tk.Canvas(
            outer,
            bg="white",
            highlightthickness=0
        )
        scrollbar = tk.Scrollbar(
            outer,
            orient="vertical",
            command=canvas.yview
        )

        content = tk.Frame(
            canvas,
            bg="white",
            padx=25,
            pady=15
        )

        content.bind(
            "<Configure>",
            lambda event: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas_window = canvas.create_window(
            (0, 0),
            window=content,
            anchor="nw"
        )

        canvas.bind(
            "<Configure>",
            lambda event: canvas.itemconfigure(
                canvas_window,
                width=event.width
            )
        )

        canvas.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        # Destination name
        tk.Label(
            content,
            text=name,
            font=("Arial", 21, "bold"),
            bg="white",
            fg="#246B3C",
            wraplength=490
        ).pack(pady=(5, 10))

        # Location
        tk.Label(
            content,
            text=f"📍 {location}",
            font=("Arial", 13),
            bg="white",
            fg="#555555"
        ).pack(pady=(0, 20))

        # Description
        tk.Label(
            content,
            text="About This Destination",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#246B3C"
        ).pack(anchor="w", pady=(0, 8))

        description_label = tk.Label(
            content,
            text=description,
            font=("Arial", 12),
            bg="white",
            fg="#444444",
            justify="left",
            anchor="w",
            wraplength=490
        )
        description_label.pack(
            fill="x",
            pady=(0, 20)
        )

        # Attractions
        tk.Label(
            content,
            text="Main Attractions",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#246B3C"
        ).pack(anchor="w", pady=(0, 8))

        attractions_label = tk.Label(
            content,
            text=attractions,
            font=("Arial", 12),
            bg="white",
            fg="#444444",
            justify="left",
            anchor="w",
            wraplength=490
        )
        attractions_label.pack(
            fill="x",
            pady=(0, 20)
        )

        # Estimated cost
        tk.Label(
            content,
            text=f"Estimated Cost: ₹{cost:,.2f} per person",
            font=("Arial", 14, "bold"),
            bg="#DDF0E0",
            fg="#246B3C",
            pady=15
        ).pack(fill="x", pady=(5, 20))

        # Contact Admin button
        contact_button = tk.Button(
            content,
            text="Contact Admin",
            font=("Arial", 12, "bold"),
            bg="#287A45",
            fg="white",
            activebackground="#1B5E32",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            pady=10,
            command=self.contact_admin
        )
        contact_button.pack(
            fill="x",
            pady=(0, 10)
        )

        contact_button.bind(
            "<Enter>",
            lambda event: contact_button.config(bg="#1B5E32")
        )
        contact_button.bind(
            "<Leave>",
            lambda event: contact_button.config(bg="#287A45")
        )

        # Close button
        tk.Button(
            content,
            text="Close",
            font=("Arial", 11, "bold"),
            bg="#E4F0E6",
            fg="#246B3C",
            activebackground="#D2E5D5",
            relief="flat",
            cursor="hand2",
            pady=8,
            command=self.root.destroy
        ).pack(fill="x", pady=(0, 10))

    def contact_admin(self):

        enquiry_window = tk.Toplevel(self.root)
        enquiry_window.title("EcoTrail - Contact Admin")
        enquiry_window.geometry("500x430")
        enquiry_window.minsize(420, 380)
        enquiry_window.configure(bg="#EAF5EA")

        tk.Label(
            enquiry_window,
            text="🌿 Send Tour Enquiry",
            font=("Arial", 20, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(25, 15))

        panel = tk.Frame(
            enquiry_window,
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
            pady=(0, 25)
        )

        tk.Label(
            panel,
            text="Write your message to the admin:",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#246B3C",
            anchor="w"
        ).pack(fill="x", pady=(0, 10))

        message_box = tk.Text(
            panel,
            font=("Arial", 12),
            height=7,
            bg="#F7FBF7",
            fg="#333333",
            relief="solid",
            bd=1,
            wrap="word"
        )
        message_box.pack(
            fill="both",
            expand=True,
            pady=(0, 15)
        )

        def send_enquiry():
            message = message_box.get(
                "1.0", tk.END
            ).strip()

            if not message:
                messagebox.showwarning(
                    "Missing Message",
                    "Please enter your message.",
                    parent=enquiry_window
                )
                return

            try:
                add_tour_enquiry(
                    self.user_id,
                    self.destination_id,
                    message
                )

                messagebox.showinfo(
                    "Success",
                    "Your enquiry has been sent to the admin!",
                    parent=enquiry_window
                )

                enquiry_window.destroy()

            except Exception as error:
                messagebox.showerror(
                    "Error",
                    f"Unable to send enquiry:\n{error}",
                    parent=enquiry_window
                )

        send_button = tk.Button(
            panel,
            text="Send Enquiry",
            font=("Arial", 12, "bold"),
            bg="#287A45",
            fg="white",
            activebackground="#1B5E32",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            pady=10,
            command=send_enquiry
        )
        send_button.pack(fill="x")

        message_box.focus_set()
