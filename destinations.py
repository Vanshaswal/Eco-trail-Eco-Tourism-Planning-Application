
import tkinter as tk
from tkinter import messagebox
from database import get_destinations
from destination_details import DestinationDetails


class DestinationPage:

    def __init__(self, root, user_id):
        self.root = root
        self.user_id = user_id

        self.root.title("EcoTrail - Explore Destinations")
        self.root.geometry("800x650")
        self.root.minsize(650, 550)
        self.root.configure(bg="#EAF5EA")

        self.destinations = get_destinations()
        self.filtered_destinations = self.destinations.copy()

        self.create_page()

    def create_page(self):

        # Main centered container
        container = tk.Frame(
            self.root,
            bg="#EAF5EA"
        )
        container.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=25
        )

        # Heading
        tk.Label(
            container,
            text="🌿 Explore Destinations",
            font=("Arial", 24, "bold"),
            bg="#EAF5EA",
            fg="#246B3C"
        ).pack(pady=(5, 5))

        tk.Label(
            container,
            text="Discover beautiful natural places in India",
            font=("Arial", 12),
            bg="#EAF5EA",
            fg="#666666"
        ).pack(pady=(0, 20))

        # White content panel
        panel = tk.Frame(
            container,
            bg="white",
            padx=25,
            pady=20,
            highlightbackground="#CDE5D0",
            highlightthickness=1
        )
        panel.pack(fill="both", expand=True)

        # Search label
        tk.Label(
            panel,
            text="Search by destination or location",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#246B3C",
            anchor="w"
        ).pack(fill="x", pady=(0, 8))

        # Search box
        self.search_entry = tk.Entry(
            panel,
            font=("Arial", 12),
            bg="#F7FBF7",
            fg="#333333",
            relief="solid",
            bd=1
        )
        self.search_entry.pack(
            fill="x",
            ipady=8,
            pady=(0, 12)
        )

        self.search_entry.bind(
            "<KeyRelease>",
            self.search_destinations
        )

        # Count label
        self.count_label = tk.Label(
            panel,
            text="",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#666666",
            anchor="w"
        )
        self.count_label.pack(fill="x", pady=(0, 8))

        # List frame with scrollbar
        list_frame = tk.Frame(panel, bg="white")
        list_frame.pack(fill="both", expand=True)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")

        self.destination_list = tk.Listbox(
            list_frame,
            font=("Arial", 13),
            bg="#F7FBF7",
            fg="#246B3C",
            selectbackground="#287A45",
            selectforeground="white",
            activestyle="none",
            relief="flat",
            bd=0,
            highlightthickness=1,
            highlightbackground="#D5E5D8",
            height=10,
            yscrollcommand=scrollbar.set,
            selectmode=tk.SINGLE,
            exportselection=False
        )
        self.destination_list.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.config(
            command=self.destination_list.yview
        )

        self.destination_list.bind(
            "<Double-Button-1>",
            lambda event: self.view_details()
        )

        self.show_destinations()

        # Details button
        self.details_button = tk.Button(
            panel,
            text="View Destination Details",
            font=("Arial", 12, "bold"),
            bg="#287A45",
            fg="white",
            activebackground="#1B5E32",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            pady=10,
            command=self.view_details
        )
        self.details_button.pack(
            fill="x",
            pady=(18, 0)
        )

        self.details_button.bind(
            "<Enter>",
            lambda event: self.details_button.config(
                bg="#1B5E32"
            )
        )

        self.details_button.bind(
            "<Leave>",
            lambda event: self.details_button.config(
                bg="#287A45"
            )
        )

        self.search_entry.focus_set()

    def show_destinations(self):

        self.destination_list.delete(0, tk.END)

        for destination in self.filtered_destinations:
            name = destination[1]
            location = destination[2]

            self.destination_list.insert(
                tk.END,
                f"  {name}  |  {location}"
            )

        count = len(self.filtered_destinations)

        self.count_label.config(
            text=f"{count} destination(s) found"
        )

    def search_destinations(self, event=None):

        search_text = self.search_entry.get().strip().lower()

        self.filtered_destinations = [
            destination
            for destination in self.destinations
            if search_text in destination[1].lower()
            or search_text in destination[2].lower()
        ]

        self.show_destinations()

    def view_details(self):

        selection = self.destination_list.curselection()

        if not selection:
            messagebox.showwarning(
                "Select Destination",
                "Please select a destination first.",
                parent=self.root
            )
            return

        index = selection[0]

        destination_id = self.filtered_destinations[index][0]

        details_window = tk.Toplevel(self.root)

        DestinationDetails(
            details_window,
            destination_id,
            self.user_id
        )
