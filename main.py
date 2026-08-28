"""
main.py - Modern Tkinter Graphical User Interface entry point.
"""

import tkinter as tk
from tkinter import ttk, messagebox

import bmi
import database
import graph


class BMICalculatorApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Advanced BMI Health Tracker")
        self.root.geometry("820x680")
        self.root.resizable(False, False)
        
        # Color Palette - Modern Light Theme
        self.COLOR_BG = "#F5F7FA"
        self.COLOR_CARD = "#FFFFFF"
        self.COLOR_PRIMARY = "#3F51B5"
        self.COLOR_PRIMARY_HOVER = "#303F9F"
        self.COLOR_TEXT_DARK = "#212121"
        self.COLOR_TEXT_MUTED = "#666666"

        self.root.configure(bg=self.COLOR_BG)
        
        # Initialize Database
        database.init_db()

        # Apply Global Tkinter Styles
        self._configure_styles()

        # Build Interface
        self._build_gui()

    def _configure_styles(self) -> None:
        """Configures ttk styles for treeview and widgets."""
        style = ttk.Style()
        style.theme_use("clam")
        
        # Treeview styling
        style.configure(
            "Treeview",
            background="#FFFFFF",
            foreground="#212121",
            rowheight=28,
            fieldbackground="#FFFFFF",
            font=("Segoe UI", 10)
        )
        style.configure(
            "Treeview.Heading",
            background="#E8EAF6",
            foreground="#3F51B5",
            font=("Segoe UI", 10, "bold")
        )
        style.map("Treeview", background=[('selected', '#C5CAE9')])

    def _build_gui(self) -> None:
        """Constructs all UI elements."""
        # --- Header Section ---
        header_frame = tk.Frame(self.root, bg=self.COLOR_PRIMARY, height=80)
        header_frame.pack(fill=tk.X, side=tk.TOP)

        title_label = tk.Label(
            header_frame,
            text="⚖️ Advanced BMI Calculator & Health Tracker",
            font=("Segoe UI", 18, "bold"),
            fg="#FFFFFF",
            bg=self.COLOR_PRIMARY,
            pady=20
        )
        title_label.pack()

        # --- Main Layout Container ---
        main_container = tk.Frame(self.root, bg=self.COLOR_BG, padx=20, pady=20)
        main_container.pack(fill=tk.BOTH, expand=True)

        # --- Input Section (Left) ---
        input_card = tk.LabelFrame(
            main_container,
            text=" User Information ",
            font=("Segoe UI", 11, "bold"),
            fg=self.COLOR_PRIMARY,
            bg=self.COLOR_CARD,
            bd=1,
            relief=tk.SOLID,
            padx=15,
            pady=15
        )
        input_card.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        # Input Fields
        fields = [
            ("👤 Name:", "entry_name"),
            ("🎂 Age (Years):", "entry_age"),
            ("⚖️ Weight (kg):", "entry_weight"),
            ("📏 Height (cm):", "entry_height")
        ]

        for idx, (label_text, attr_name) in enumerate(fields):
            lbl = tk.Label(
                input_card,
                text=label_text,
                font=("Segoe UI", 10, "bold"),
                bg=self.COLOR_CARD,
                fg=self.COLOR_TEXT_DARK
            )
            lbl.grid(row=idx * 2, column=0, sticky="w", pady=(5, 2))

            entry = tk.Entry(
                input_card,
                font=("Segoe UI", 11),
                bd=1,
                relief=tk.SOLID,
                width=24,
                highlightthickness=1,
                highlightcolor=self.COLOR_PRIMARY
            )
            entry.grid(row=idx * 2 + 1, column=0, sticky="w", pady=(0, 8))
            setattr(self, attr_name, entry)

        # Buttons Frame
        btn_frame = tk.Frame(input_card, bg=self.COLOR_CARD)
        btn_frame.grid(row=8, column=0, pady=(15, 0), sticky="ew")

        btn_calc = tk.Button(
            btn_frame,
            text="🧮 Calculate BMI",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLOR_PRIMARY,
            fg="#FFFFFF",
            activebackground=self.COLOR_PRIMARY_HOVER,
            activeforeground="#FFFFFF",
            bd=0,
            padx=12,
            pady=8,
            cursor="hand2",
            command=self.handle_calculate
        )
        btn_calc.pack(fill=tk.X, pady=(0, 5))

        btn_clear = tk.Button(
            btn_frame,
            text="🧹 Clear Fields",
            font=("Segoe UI", 9, "bold"),
            bg="#9E9E9E",
            fg="#FFFFFF",
            activebackground="#757575",
            activeforeground="#FFFFFF",
            bd=0,
            padx=10,
            pady=5,
            cursor="hand2",
            command=self.clear_inputs
        )
        btn_clear.pack(fill=tk.X)

        # --- Output & Actions Section (Right) ---
        right_container = tk.Frame(main_container, bg=self.COLOR_BG)
        right_container.grid(row=0, column=1, sticky="nsew")

        # Result Display Card
        self.result_card = tk.LabelFrame(
            right_container,
            text=" Analysis Result ",
            font=("Segoe UI", 11, "bold"),
            fg=self.COLOR_PRIMARY,
            bg=self.COLOR_CARD,
            bd=1,
            relief=tk.SOLID,
            padx=15,
            pady=15,
            width=400,
            height=250
        )
        self.result_card.pack_propagate(False)
        self.result_card.pack(fill=tk.X, pady=(0, 15))

        self.lbl_result_val = tk.Label(
            self.result_card,
            text="--.--",
            font=("Segoe UI", 36, "bold"),
            bg=self.COLOR_CARD,
            fg=self.COLOR_TEXT_MUTED
        )
        self.lbl_result_val.pack(pady=(5, 0))

        self.lbl_result_cat = tk.Label(
            self.result_card,
            text="Enter details to calculate",
            font=("Segoe UI", 12, "bold"),
            bg=self.COLOR_CARD,
            fg=self.COLOR_TEXT_MUTED
        )
        self.lbl_result_cat.pack(pady=(0, 5))

        self.lbl_result_tip = tk.Label(
            self.result_card,
            text="",
            font=("Segoe UI", 9, "italic"),
            bg=self.COLOR_CARD,
            fg=self.COLOR_TEXT_DARK,
            wraplength=350,
            justify=tk.CENTER
        )
        self.lbl_result_tip.pack(pady=(5, 0))

        # Analytics Action Buttons
        action_card = tk.LabelFrame(
            right_container,
            text=" Analytics & History ",
            font=("Segoe UI", 11, "bold"),
            fg=self.COLOR_PRIMARY,
            bg=self.COLOR_CARD,
            bd=1,
            relief=tk.SOLID,
            padx=15,
            pady=15
        )
        action_card.pack(fill=tk.BOTH, expand=True)

        btn_history = tk.Button(
            action_card,
            text="📋 View All Records",
            font=("Segoe UI", 10, "bold"),
            bg="#009688",
            fg="#FFFFFF",
            activebackground="#00796B",
            activeforeground="#FFFFFF",
            bd=0,
            pady=8,
            cursor="hand2",
            command=self.show_history_window
        )
        btn_history.pack(fill=tk.X, pady=(0, 8))

        btn_graph = tk.Button(
            action_card,
            text="📈 Show User BMI Trend",
            font=("Segoe UI", 10, "bold"),
            bg="#673AB7",
            fg="#FFFFFF",
            activebackground="#512DA8",
            activeforeground="#FFFFFF",
            bd=0,
            pady=8,
            cursor="hand2",
            command=self.handle_show_graph
        )
        btn_graph.pack(fill=tk.X, pady=(0, 8))

        btn_exit = tk.Button(
            action_card,
            text="❌ Exit Application",
            font=("Segoe UI", 10, "bold"),
            bg="#E53935",
            fg="#FFFFFF",
            activebackground="#C62828",
            activeforeground="#FFFFFF",
            bd=0,
            pady=8,
            cursor="hand2",
            command=self.root.quit
        )
        btn_exit.pack(fill=tk.X)

    # --- Controller Logic ---
    def handle_calculate(self) -> None:
        """Validates input, calculates BMI, updates UI, and persists data."""
        try:
            name, age, weight, height_m = bmi.validate_inputs(
                self.entry_name.get(),
                self.entry_age.get(),
                self.entry_weight.get(),
                self.entry_height.get()
            )
        except ValueError as err:
            messagebox.showerror("Input Error", str(err))
            return

        bmi_val = bmi.calculate_bmi(weight, height_m)
        category, color, tip = bmi.get_bmi_category(bmi_val)

        # Update Result UI Card with dynamic dynamic color coding
        self.lbl_result_val.config(text=f"{bmi_val:.1f}", fg=color)
        self.lbl_result_cat.config(text=f"Category: {category}", fg=color)
        self.lbl_result_tip.config(text=f"💡 Recommendation: {tip}")

        # Save to database (Store height back in cm)
        database.save_record(name, age, weight, height_m * 100, bmi_val, category)
        messagebox.showinfo("Success", f"BMI calculated successfully and saved for {name}!")

    def clear_inputs(self) -> None:
        """Clears all input fields and resets the result display."""
        self.entry_name.delete(0, tk.END)
        self.entry_age.delete(0, tk.END)
        self.entry_weight.delete(0, tk.END)
        self.entry_height.delete(0, tk.END)

        self.lbl_result_val.config(text="--.--", fg=self.COLOR_TEXT_MUTED)
        self.lbl_result_cat.config(text="Enter details to calculate", fg=self.COLOR_TEXT_MUTED)
        self.lbl_result_tip.config(text="")

    def show_history_window(self) -> None:
        """Opens a modal window listing all recorded logs in a Treeview table."""
        history_win = tk.Toplevel(self.root)
        history_win.title("Historical BMI Records")
        history_win.geometry("750x420")
        history_win.resizable(False, False)
        history_win.grab_set()

        lbl_title = tk.Label(
            history_win,
            text="📊 Historical Assessment Records",
            font=("Segoe UI", 12, "bold"),
            fg=self.COLOR_PRIMARY,
            pady=10
        )
        lbl_title.pack()

        # Treeview Scrollbar & Frame
        tree_frame = tk.Frame(history_win, padx=10, pady=10)
        tree_frame.pack(fill=tk.BOTH, expand=True)

        scroll_y = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        
        columns = ("ID", "Name", "Age", "Weight (kg)", "Height (cm)", "BMI", "Category", "Date")
        tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            yscrollcommand=scroll_y.set,
            height=10
        )
        scroll_y.config(command=tree.yview)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Configure Table Headings & Columns
        col_widths = {"ID": 40, "Name": 120, "Age": 50, "Weight (kg)": 85, "Height (cm)": 85, "BMI": 60, "Category": 100, "Date": 130}
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=col_widths.get(col, 80), anchor=tk.CENTER)

        # Populate Data
        records = database.get_all_records()
        for row in records:
            tree.insert("", tk.END, values=row)

    def handle_show_graph(self) -> None:
        """Prompts for a user name and renders their BMI trend graph."""
        name = self.entry_name.get().strip()
        if not name:
            messagebox.showwarning("Name Required", "Please enter a user name in the input box to view their graph trend.")
            return

        records = database.get_records_by_name(name)
        if not records:
            messagebox.showinfo("No Records Found", f"No historical records found for user: '{name}'.")
            return

        graph.plot_bmi_history(name, records)


def main() -> None:
    root = tk.Tk()
    app = BMICalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()