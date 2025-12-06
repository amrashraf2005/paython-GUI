import tkinter as tk
from tkinter import messagebox





class RestaurantApp:
        def __init__(self, master):
                self.master = master
                master.title("Bistro — Restaurant Ordering")
                master.geometry("820x620")
                master.configure(bg="#fff5e6")

                # Menu grouped by category
                self.menu = {
                        "Drinks": [
                                ("Tea", 20),
                                ("Coffee", 50),
                                ("Latte", 70),
                        ],
                        "Mains": [
                                ("Fried Chicken", 140),
                                ("Beef Steak", 225),
                                ("Pasta", 130),
                                ("Koshari", 50),
                        ],
                        "Desserts": [
                                ("Cheesecake", 75),
                                ("Chocolate cake", 80),
                                ("Brownies", 85),
                        ],
                }

                self.quantities = {}
                self.tip_percent = tk.IntVar(value=0)

                self._build_header()
                self._build_layout()

        def _header_style(self, widget):
                widget.config(bg="#fff5e6", fg="#6b2e2e", font=("Segoe UI", 14, "bold"))

        def _build_header(self):
                header = tk.Frame(self.master, bg="#fff5e6")
                header.grid(row=0, column=0, columnspan=3, sticky="we", padx=18, pady=(12,6))

                title = tk.Label(header, text="Bistro", font=("Segoe UI", 28, "bold"), fg="#8b0000", bg="#fff5e6")
                title.pack(side=tk.LEFT)


        def _build_layout(self):
                
                self.master.grid_columnconfigure(0, weight=1)
                self.master.grid_columnconfigure(1, weight=1)
                self.master.grid_columnconfigure(2, weight=1)
                self.master.grid_rowconfigure(1, weight=0)
                self.master.grid_rowconfigure(2, weight=0)
                content_frame = tk.Frame(self.master, bg="#fff5e6")
                content_frame.grid(row=1, column=0, columnspan=3, sticky="nsew")

                # Canvas + scrollbar
                canvas = tk.Canvas(content_frame, bg="#fff5e6", highlightthickness=0)
                v_scroll = tk.Scrollbar(content_frame, orient=tk.VERTICAL, command=canvas.yview)
                canvas.configure(yscrollcommand=v_scroll.set)
                canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
                v_scroll.pack(side=tk.RIGHT, fill=tk.Y)

                inner = tk.Frame(canvas, bg="#fff5e6")
                window_id = canvas.create_window((0,0), window=inner, anchor="nw")

                def _on_canvas_resize(event):
                        canvas.itemconfig(window_id, width=event.width)

                canvas.bind("<Configure>", _on_canvas_resize)

                inner.grid_columnconfigure(0, weight=1)
                inner.grid_columnconfigure(1, weight=1)
                inner.grid_columnconfigure(2, weight=1)
                inner.grid_rowconfigure(0, weight=1)

                for idx, (cat, items) in enumerate(self.menu.items()):
                        cat_frame = tk.LabelFrame(inner, text=cat, bg="#fff5e6", fg="#6b2e2e", font=("Segoe UI", 10, "bold"))
                        cat_frame.grid(row=0, column=idx, sticky="nsew", padx=8, pady=6)
                        inner.grid_columnconfigure(idx, weight=1)

                        for name, price in items:
                                row = tk.Frame(cat_frame, bg="#fff5e6")
                                row.pack(fill=tk.X, padx=6, pady=3)

                                tk.Label(row, text=f"{name}", bg="#fff5e6", fg="#3b2b2b", font=("Segoe UI", 10)).pack(side=tk.LEFT, fill=tk.X, expand=True)
                                tk.Label(row, text=f"{price} EGP", bg="#fff5e6", fg="#3b2b2b", font=("Segoe UI", 10)).pack(side=tk.LEFT, padx=8)

                                var = tk.IntVar(value=0)
                                self.quantities[name] = (var, price)
                                sp = tk.Spinbox(row, from_=0, to=20, textvariable=var, width=4, font=("Segoe UI", 9))
                                sp.pack(side=tk.RIGHT)


                def _on_config(event):
                        canvas.configure(scrollregion=canvas.bbox("all"))

                inner.bind("<Configure>", _on_config)


                summary_frame = tk.Frame(self.master, bg="#fff5e6")
                summary_frame.grid(row=2, column=0, columnspan=3, sticky="we", padx=18, pady=12)

                summ_inner = tk.Frame(summary_frame, bg="#fff5e6")
                summ_inner.pack(anchor="center")

                tk.Label(summ_inner, text="Order Summary", font=("Segoe UI", 16, "bold"), bg="#fff5e6", fg="#6b2e2e").pack(pady=(6,4))

                self.subtotal_lbl = tk.Label(summ_inner, text="Subtotal: 0 EGP", bg="#fff5e6", fg="#3b2b2b", font=("Segoe UI", 11))
                self.subtotal_lbl.pack(pady=(4,2))

                # Tip selection
                tip_frame = tk.Frame(summ_inner, bg="#fff5e6")
                tip_frame.pack(pady=(8,2))
                tk.Label(tip_frame, text="Tip:", bg="#fff5e6", fg="#3b2b2b", font=("Segoe UI", 11)).pack(side=tk.LEFT)
                for p in (0, 5, 10, 15):
                        rb = tk.Radiobutton(tip_frame, text=f"{p}%", variable=self.tip_percent, value=p, bg="#fff5e6")
                        rb.pack(side=tk.LEFT, padx=6)

                self.tip_lbl = tk.Label(summ_inner, text="Tip: 0 EGP", bg="#fff5e6", fg="#3b2b2b", font=("Segoe UI", 11))
                self.tip_lbl.pack(pady=2)

                self.total_lbl = tk.Label(summ_inner, text="Total: 0 EGP", bg="#fff5e6", fg="#8b0000", font=("Segoe UI", 14, "bold"))
                self.total_lbl.pack(pady=(10,4))

                # Action buttons 
                actions = tk.Frame(summ_inner, bg="#fff5e6")
                actions.pack(pady=12)

                checkout_btn = tk.Button(actions, text="Checkout", command=self.checkout, bg="#27ae60", fg="white", font=("Segoe UI", 11, "bold"), padx=14, pady=6)
                checkout_btn.pack(side=tk.LEFT, padx=(0,10))

                restart_btn = tk.Button(actions, text="Restart", command=self.clear_order, bg="#f39c12", fg="white", font=("Segoe UI", 11), padx=14, pady=6)
                restart_btn.pack(side=tk.LEFT, padx=(0,10))

                close_btn = tk.Button(actions, text="Close", command=self.master.quit, bg="#c0392b", fg="white", font=("Segoe UI", 11), padx=14, pady=6)
                close_btn.pack(side=tk.LEFT)

        def calculate(self):
                subtotal = 0
                for name, (var, price) in self.quantities.items():
                        qty = var.get()
                        try:
                                qty = int(qty)
                        except Exception:
                                qty = 0
                        subtotal += price * qty

                tip_amt = subtotal * (self.tip_percent.get() / 100.0)
                total = subtotal +  tip_amt

                self.subtotal_lbl.config(text=f"Subtotal: {int(subtotal)} EGP")
                self.tip_lbl.config(text=f"Tip: {int(tip_amt)} EGP")
                self.total_lbl.config(text=f"Total: {int(total)} EGP")

                if subtotal > 0:
                        messagebox.showinfo("Order Total", f"Your total is {int(total)} EGP\nThank you!")

        def checkout(self):
                # calculate 
                self.calculate()
                total_text = self.total_lbl.cget("text")
                confirm = messagebox.askyesno("Checkout", f"{total_text}\n\nProceed to checkout?")
                if confirm:
                        messagebox.showinfo("Order Placed", "Thank you — your order has been placed!")

        def clear_order(self):
                for var, _ in self.quantities.values():
                        var.set(0)
                self.tip_percent.set(0)
                self.subtotal_lbl.config(text="Subtotal: 0 EGP")
                self.tip_lbl.config(text="Tip: 0 EGP")
                self.total_lbl.config(text="Total: 0 EGP")
                messagebox.showinfo("Cleared", "Order cleared.")


if __name__ == "__main__":
        root = tk.Tk()
        app = RestaurantApp(root)
        root.mainloop()
