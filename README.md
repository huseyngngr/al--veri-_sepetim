# 🛒 My Pocket Calculator — Market Price Comparison

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey?logo=sqlite)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-orange)
![License](https://img.shields.io/badge/License-MIT-green)

**My Pocket Calculator** is a desktop application built with Python and Tkinter that helps you build the most affordable shopping cart by comparing product prices across three different markets in real time.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔍 **Product Search** | Instantly filter the product list as you type |
| 🛒 **Cart Management** | Add products by piece or kg, remove items, or clear the entire cart |
| 💰 **Price Comparison** | Calculates your cart total for all three markets simultaneously |
| 🏆 **Best Deal Highlight** | Color-codes the cheapest (green), middle (yellow), and most expensive (red) market |
| 💵 **Savings Display** | Shows exactly how much you save by choosing the cheapest market |
| 🕒 **Calculation History** | Keeps a log of your last 8 calculations with timestamps |
| 📦 **70+ Products** | Covers bakery, dairy, fruits, vegetables, meat, beverages, pantry staples, and household items |

---

## 🗂️ Product Categories

- **Bakery & Grains** — Bread, Pasta, Rice, Flour, Oats, and more
- **Dairy & Eggs** — Milk, Eggs, Cheese, Butter, Yogurt, and more
- **Fruits & Vegetables** — Apple, Banana, Tomato, Spinach, Broccoli, and more
- **Meat & Protein** — Chicken Breast, Ground Beef, Salmon, Tuna
- **Oils & Condiments** — Olive Oil, Ketchup, Mustard, Soy Sauce, and more
- **Beverages** — Tea, Coffee, Juice, Water, Cola
- **Dry Goods & Pantry** — Sugar, Salt, Honey, Cereal, Chocolate, and more
- **Cleaning & Household** — Dish Soap, Detergent, Paper Towels, Toilet Paper, and more

---

## 🖥️ Screenshots

> Run the application to see the live market comparison interface.

---

## 🛠️ Technologies Used

| Technology | Role |
|---|---|
| **Python 3.x** | Core programming language |
| **Tkinter** | Cross-platform GUI framework |
| **SQLite3** | Local database for products, prices, and history |

---

## 📁 Project Structure

```
alis-veris_sepetim/
├── main.py        # GUI and application logic (Tkinter)
├── database.py    # Database setup, queries, and helpers (SQLite)
├── market.db      # Auto-generated database file (created on first run)
└── README.md      # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- No external packages required — Tkinter and SQLite3 are bundled with Python

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Huseyin/alis-veris_sepetim.git
   cd alis-veris_sepetim
   ```

2. **Run the application:**
   ```bash
   python main.py
   ```

> ℹ️ On the first run, `market.db` and all sample products will be created automatically.

---

## 📖 How to Use

1. **Browse or search** for a product in the left panel.
2. **Set the quantity** (supports decimals for kg items).
3. Click **➕ Add to Cart** to add the item.
4. Repeat for all desired products.
5. Click **✅ Calculate** to compare totals across all three markets.
6. The app highlights the **cheapest market** and shows your potential **savings**.
7. View past comparisons in the **Recent Calculations** section.

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

- Open an [issue](../../issues) to report bugs or suggest features
- Submit a [pull request](../../pulls) with improvements

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<p align="center">Made with ❤️ using Python & Tkinter</p>
