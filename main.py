import tkinter as tk
from tkinter import ttk, messagebox
import database

BG        = "#F0F4F8"
PANEL     = "#FFFFFF"
ACCENT    = "#2563EB"
ACCENT_HV = "#1D4ED8"
DANGER    = "#DC2626"
SUCCESS   = "#16A34A"
WARNING   = "#D97706"
TEXT      = "#1E293B"
MUTED     = "#64748B"
BORDER    = "#CBD5E1"
BEST_BG   = "#DCFCE7"
WORST_BG  = "#FEE2E2"
MID_BG    = "#FEF9C3"


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        database.init_db()

        self.title("My Pocket Calculator – Market Price Comparison")
        self.geometry("1060x680")
        self.resizable(True, True)
        self.state("zoomed")
        self.configure(bg=BG)

        self._products = database.get_products()   # (id, name, pa, pb, pc, unit)
        self._cart: list[dict] = []                # {id, name, qty, unit}
        self._market_cards: list[dict] = []

        self._build_ui()
        self._populate_product_list()

    # ── Main layout ───────────────────────────────────────────────────────────
    def _build_ui(self):
        self.columnconfigure(1, weight=1)
        self.rowconfigure(1, weight=1)

        hdr = tk.Frame(self, bg=ACCENT, pady=11)
        hdr.grid(row=0, column=0, columnspan=2, sticky="ew")
        tk.Label(
            hdr, text="🛒  My Pocket Calculator  —  Market Price Comparison",
            font=("Segoe UI", 16, "bold"), bg=ACCENT, fg="white",
        ).pack()

        left = tk.Frame(self, bg=PANEL, padx=12, pady=12)
        left.grid(row=1, column=0, sticky="nsew", padx=(10, 5), pady=10)
        self._build_left(left)

        right = tk.Frame(self, bg=PANEL, padx=12, pady=12)
        right.grid(row=1, column=1, sticky="nsew", padx=(5, 10), pady=10)
        self._build_right(right)

    # ── Left panel ────────────────────────────────────────────────────────────
    def _build_left(self, p):
        p.rowconfigure(2, weight=1)
        p.columnconfigure(0, weight=1)

        tk.Label(p, text="Select Product", font=("Segoe UI", 11, "bold"),
                 bg=PANEL, fg=TEXT).grid(row=0, column=0, sticky="w")

        # Search box
        self._search_var = tk.StringVar()
        self._search_var.trace_add("write", lambda *_: self._filter_products())
        sf = tk.Frame(p, bg=BORDER, bd=1)
        sf.grid(row=1, column=0, sticky="ew", pady=(6, 4))
        tk.Entry(
            sf, textvariable=self._search_var,
            font=("Segoe UI", 10), bd=0, bg=PANEL, fg=TEXT, insertbackground=TEXT,
        ).pack(fill="x", padx=4, pady=4)

        # Product Treeview: Product | A | B | C | Unit
        tf = tk.Frame(p, bg=PANEL)
        tf.grid(row=2, column=0, sticky="nsew")
        tf.rowconfigure(0, weight=1)
        tf.columnconfigure(0, weight=1)

        style = ttk.Style()
        style.configure("P.Treeview", font=("Segoe UI", 9), rowheight=24)
        style.configure("P.Treeview.Heading", font=("Segoe UI", 9, "bold"))

        self._prod_tree = ttk.Treeview(
            tf, columns=("name", "a", "b", "c", "unit"),
            show="headings", style="P.Treeview",
            height=16, selectmode="browse",
        )
        for col, txt, w, anchor in [
            ("name", "Product",  115, "w"),
            ("a",    "Mkt A",     62, "center"),
            ("b",    "Mkt B",     62, "center"),
            ("c",    "Mkt C",     62, "center"),
            ("unit", "Unit",      50, "center"),
        ]:
            self._prod_tree.heading(col, text=txt)
            self._prod_tree.column(col, width=w, anchor=anchor)

        sb = ttk.Scrollbar(tf, orient="vertical", command=self._prod_tree.yview)
        self._prod_tree.configure(yscrollcommand=sb.set)
        self._prod_tree.grid(row=0, column=0, sticky="nsew")
        sb.grid(row=0, column=1, sticky="ns")

        # Reset quantity and show unit on product selection
        self._prod_tree.bind("<<TreeviewSelect>>", self._on_product_select)

        # Quantity + unit label + Add button
        bot = tk.Frame(p, bg=PANEL)
        bot.grid(row=3, column=0, sticky="ew", pady=(8, 0))

        tk.Label(bot, text="Qty:", font=("Segoe UI", 10),
                 bg=PANEL, fg=TEXT).pack(side="left")

        self._qty_var = tk.StringVar(value="1")
        vcmd = (self.register(self._validate_qty), "%P")
        tk.Entry(
            bot, textvariable=self._qty_var, width=6,
            font=("Segoe UI", 10), validate="key", validatecommand=vcmd,
            bd=1, relief="solid", bg=BG, fg=TEXT,
        ).pack(side="left", padx=6)

        self._unit_label_var = tk.StringVar(value="")
        tk.Label(bot, textvariable=self._unit_label_var,
                 font=("Segoe UI", 10, "bold"), bg=PANEL, fg=ACCENT,
                 width=6).pack(side="left")

        self._btn(bot, "➕  Add to Cart", self._add_to_cart, ACCENT).pack(
            side="left", expand=True, fill="x", padx=(6, 0)
        )

    # ── Right panel ───────────────────────────────────────────────────────────
    def _build_right(self, p):
        p.rowconfigure(1, weight=1)
        p.columnconfigure(0, weight=1)

        tk.Label(p, text="My Cart", font=("Segoe UI", 11, "bold"),
                 bg=PANEL, fg=TEXT).grid(row=0, column=0, sticky="w")

        # Cart Treeview: Product | Qty | Unit
        cf = tk.Frame(p, bg=PANEL)
        cf.grid(row=1, column=0, sticky="nsew", pady=(4, 0))
        cf.rowconfigure(0, weight=1)
        cf.columnconfigure(0, weight=1)

        self._cart_tree = ttk.Treeview(
            cf, columns=("product", "qty", "unit"),
            show="headings", height=7, selectmode="browse",
        )
        self._cart_tree.heading("product", text="Product")
        self._cart_tree.heading("qty",     text="Qty")
        self._cart_tree.heading("unit",    text="Unit")
        self._cart_tree.column("product", width=250, anchor="w")
        self._cart_tree.column("qty",     width=80,  anchor="center")
        self._cart_tree.column("unit",    width=60,  anchor="center")

        csb = ttk.Scrollbar(cf, orient="vertical", command=self._cart_tree.yview)
        self._cart_tree.configure(yscrollcommand=csb.set)
        self._cart_tree.grid(row=0, column=0, sticky="nsew")
        csb.grid(row=0, column=1, sticky="ns")

        # Cart buttons
        br = tk.Frame(p, bg=PANEL)
        br.grid(row=2, column=0, sticky="ew", pady=(6, 8))
        self._btn(br, "🗑  Remove",      self._remove_selected, DANGER).pack(side="left", padx=(0, 6))
        self._btn(br, "🧹  Clear Cart",  self._clear_cart,      WARNING).pack(side="left")
        self._btn(br, "✅  Calculate",   self._calculate,       SUCCESS).pack(side="right")

        # Market comparison section
        tk.Label(p, text="Market Comparison", font=("Segoe UI", 10, "bold"),
                 bg=PANEL, fg=TEXT).grid(row=3, column=0, sticky="w", pady=(2, 6))

        cards_frame = tk.Frame(p, bg=PANEL)
        cards_frame.grid(row=4, column=0, sticky="ew")
        cards_frame.columnconfigure((0, 1, 2), weight=1)

        for i, market_name in enumerate(["Market A", "Market B", "Market C"]):
            card = tk.Frame(cards_frame, bg=BG, bd=2, relief="groove", padx=12, pady=10)
            card.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 6, 0))

            name_lbl = tk.Label(card, text=market_name,
                                font=("Segoe UI", 10, "bold"), bg=BG, fg=TEXT)
            name_lbl.pack()

            total_var = tk.StringVar(value="—")
            total_lbl = tk.Label(card, textvariable=total_var,
                                 font=("Segoe UI", 13, "bold"), bg=BG, fg=MUTED)
            total_lbl.pack(pady=(4, 2))

            badge_var = tk.StringVar(value="")
            badge_lbl = tk.Label(card, textvariable=badge_var,
                                 font=("Segoe UI", 8, "bold"), bg=BG, fg=SUCCESS)
            badge_lbl.pack()

            self._market_cards.append({
                "frame": card, "name_lbl": name_lbl,
                "total_var": total_var, "total_lbl": total_lbl,
                "badge_var": badge_var, "badge_lbl": badge_lbl,
            })

        self._best_var = tk.StringVar(value="")
        tk.Label(p, textvariable=self._best_var,
                 font=("Segoe UI", 10, "bold"), bg=PANEL, fg=SUCCESS,
                 ).grid(row=5, column=0, sticky="w", pady=(8, 0))

        # History section
        tk.Label(p, text="Recent Calculations", font=("Segoe UI", 10, "bold"),
                 bg=PANEL, fg=MUTED).grid(row=6, column=0, sticky="w", pady=(10, 4))

        self._hist_text = tk.Text(
            p, height=4, font=("Segoe UI", 8),
            bd=1, relief="solid", bg=BG, fg=MUTED,
            state="disabled", wrap="word",
        )
        self._hist_text.grid(row=7, column=0, sticky="ew")
        self._refresh_history()

    # ── Helpers ───────────────────────────────────────────────────────────────
    def _btn(self, parent, text, command, color):
        return tk.Button(
            parent, text=text, command=command,
            font=("Segoe UI", 9, "bold"), bg=color, fg="white",
            activebackground=ACCENT_HV, activeforeground="white",
            bd=0, padx=10, pady=7, cursor="hand2", relief="flat",
        )

    @staticmethod
    def _validate_qty(value: str) -> bool:
        if value in ("", "."):
            return True
        try:
            float(value)
            return True
        except ValueError:
            return False

    # ── Product list ──────────────────────────────────────────────────────────
    def _populate_product_list(self, products=None):
        self._prod_tree.delete(*self._prod_tree.get_children())
        items = products if products is not None else self._products
        for pid, name, pa, pb, pc, unit in items:
            self._prod_tree.insert(
                "", "end", iid=str(pid),
                values=(name, f"{pa:.2f}", f"{pb:.2f}", f"{pc:.2f}", unit),
            )

    def _filter_products(self):
        term = self._search_var.get().lower()
        self._populate_product_list(
            [p for p in self._products if term in p[1].lower()]
        )

    def _selected_product(self):
        sel = self._prod_tree.selection()
        if not sel:
            return None
        return next((p for p in self._products if str(p[0]) == sel[0]), None)

    def _on_product_select(self, _event=None):
        """Reset quantity to 1 and show the unit when a product is selected."""
        product = self._selected_product()
        self._qty_var.set("1")
        if product:
            unit = product[5]
            self._unit_label_var.set(unit)
        else:
            self._unit_label_var.set("")

    # ── Cart ──────────────────────────────────────────────────────────────────
    def _add_to_cart(self):
        product = self._selected_product()
        if not product:
            messagebox.showwarning("Warning", "Please select a product from the list.")
            return

        qty_str = self._qty_var.get().strip()
        try:
            qty = float(qty_str)
            if qty <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Warning", "Please enter a valid quantity.")
            return

        pid, name, *_, unit = product

        for item in self._cart:
            if item["id"] == pid:
                item["qty"] += qty
                self._refresh_cart()
                self._reset_cards()
                return

        self._cart.append({"id": pid, "name": name, "qty": qty, "unit": unit})
        self._refresh_cart()
        self._reset_cards()

    def _refresh_cart(self):
        self._cart_tree.delete(*self._cart_tree.get_children())
        for item in self._cart:
            qty = item["qty"]
            qty_str = f"{qty:.2f}".rstrip("0").rstrip(".") if item["unit"] == "kg" else f"{int(qty)}"
            self._cart_tree.insert("", "end", values=(item["name"], qty_str, item["unit"]))

    def _remove_selected(self):
        sel = self._cart_tree.selection()
        if not sel:
            messagebox.showwarning("Warning", "Please select a row in the cart to remove.")
            return
        self._cart.pop(self._cart_tree.index(sel[0]))
        self._refresh_cart()
        self._reset_cards()

    def _clear_cart(self):
        if not self._cart:
            return
        self._cart.clear()
        self._refresh_cart()
        self._reset_cards()

    # ── Calculate ─────────────────────────────────────────────────────────────
    def _calculate(self):
        if not self._cart:
            messagebox.showwarning("Warning", "Your cart is empty. Please add products first.")
            return

        cart_pairs = [(item["id"], item["qty"]) for item in self._cart]
        totals = database.get_market_totals(cart_pairs)

        market_order = ["Market A", "Market B", "Market C"]
        values = [totals[m] for m in market_order]
        min_val = min(values)
        max_val = max(values)

        for i, (market_name, total) in enumerate(zip(market_order, values)):
            card = self._market_cards[i]
            card["total_var"].set(f"{total:,.2f} ₺".replace(",", "."))

            if total == min_val:
                bg, fg, badge = BEST_BG, SUCCESS, "✓ CHEAPEST"
            elif total == max_val and max_val != min_val:
                bg, fg, badge = WORST_BG, DANGER, "✗ MOST EXPENSIVE"
            else:
                bg, fg, badge = MID_BG, WARNING, "● MIDDLE"

            card["frame"].config(bg=bg)
            for w in (card["name_lbl"], card["total_lbl"], card["badge_lbl"]):
                w.config(bg=bg)
            card["total_lbl"].config(fg=fg)
            card["badge_var"].set(badge)
            card["badge_lbl"].config(fg=fg)

        best_market = market_order[values.index(min_val)]
        saving = max_val - min_val
        self._best_var.set(
            f"🏆  Best deal: {best_market}  |  You save {saving:.2f} ₺ vs. the most expensive"
        )

        summary = ", ".join(
            f"{item['qty']:.2f}".rstrip("0").rstrip(".") + f" {item['unit']} {item['name']}"
            for item in self._cart
        )
        database.save_history(summary, totals, best_market)
        self._refresh_history()

    def _reset_cards(self):
        for card in self._market_cards:
            card["total_var"].set("—")
            card["badge_var"].set("")
            card["frame"].config(bg=BG)
            for w in (card["name_lbl"], card["total_lbl"], card["badge_lbl"]):
                w.config(bg=BG)
            card["total_lbl"].config(fg=MUTED)
        self._best_var.set("")

    # ── History ───────────────────────────────────────────────────────────────
    def _refresh_history(self):
        rows = database.get_history(8)
        self._hist_text.config(state="normal")
        self._hist_text.delete("1.0", "end")
        if not rows:
            self._hist_text.insert("end", "No calculations yet.")
        else:
            for _, items, ta, tb, tc, chosen, created_at in rows:
                self._hist_text.insert(
                    "end",
                    f"[{created_at}]  A:{ta:.2f}  B:{tb:.2f}  C:{tc:.2f} ₺"
                    f"  → {chosen or '—'}  |  {items}\n",
                )
        self._hist_text.config(state="disabled")


if __name__ == "__main__":
    app = App()
    app.mainloop()
