
import tkinter as tk
from database import create_tables
from login import EcoTrailLogin

create_tables()

from database import create_admin
create_admin()

root = tk.Tk()
app = EcoTrailLogin(root)

root.mainloop()
