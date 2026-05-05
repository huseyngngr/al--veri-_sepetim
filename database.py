import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "market.db")

MARKET_NAMES = ["Market A", "Market B", "Market C"]

# (product_name, price_A, price_B, price_C, unit)
PRODUCT_DATA = [
    # Bakery & Grains
    ("Bread",              10.00,  12.00,   9.50, "piece"),
    ("Whole Wheat Bread",  14.00,  13.50,  15.00, "piece"),
    ("Bagel",               8.00,   7.50,   8.50, "piece"),
    ("Pasta",              20.00,  18.00,  22.00, "kg"),
    ("Rice",               35.00,  38.00,  33.00, "kg"),
    ("Flour",              25.00,  27.00,  23.00, "kg"),
    ("Oats",               40.00,  38.00,  42.00, "kg"),
    ("Cornmeal",           22.00,  20.00,  24.00, "kg"),

    # Dairy & Eggs
    ("Milk",               30.00,  28.00,  32.00, "piece"),
    ("Eggs",                5.00,   4.50,   5.50, "piece"),
    ("Butter",            120.00, 115.00, 125.00, "kg"),
    ("Cheese",            150.00, 145.00, 160.00, "kg"),
    ("Yogurt",             45.00,  42.00,  48.00, "kg"),
    ("Cream",              60.00,  58.00,  65.00, "piece"),
    ("Sour Cream",         55.00,  52.00,  58.00, "piece"),

    # Oils & Condiments
    ("Olive Oil",         180.00, 175.00, 190.00, "piece"),
    ("Sunflower Oil",      90.00,  85.00,  95.00, "piece"),
    ("Vinegar",            25.00,  23.00,  27.00, "piece"),
    ("Ketchup",            35.00,  32.00,  38.00, "piece"),
    ("Mustard",            28.00,  26.00,  30.00, "piece"),
    ("Mayonnaise",         40.00,  38.00,  43.00, "piece"),
    ("Soy Sauce",          45.00,  43.00,  48.00, "piece"),
    ("Hot Sauce",          38.00,  36.00,  40.00, "piece"),

    # Beverages
    ("Tea",               120.00, 130.00, 115.00, "piece"),
    ("Coffee",            250.00, 240.00, 260.00, "piece"),
    ("Orange Juice",       55.00,  52.00,  58.00, "piece"),
    ("Mineral Water",      10.00,   9.00,  11.00, "piece"),
    ("Cola",               35.00,  33.00,  37.00, "piece"),

    # Fruits & Vegetables
    ("Apple",              18.00,  20.00,  17.00, "kg"),
    ("Banana",             40.00,  38.00,  42.00, "kg"),
    ("Orange",             22.00,  20.00,  24.00, "kg"),
    ("Lemon",              15.00,  14.00,  16.00, "kg"),
    ("Strawberry",         60.00,  55.00,  65.00, "kg"),
    ("Grapes",             50.00,  48.00,  53.00, "kg"),
    ("Watermelon",         12.00,  11.00,  13.00, "kg"),
    ("Tomato",             15.00,  13.00,  16.00, "kg"),
    ("Potato",             12.00,  11.00,  13.00, "kg"),
    ("Onion",              10.00,   9.00,  11.00, "kg"),
    ("Garlic",             80.00,  75.00,  85.00, "kg"),
    ("Carrot",             14.00,  13.00,  15.00, "kg"),
    ("Broccoli",           30.00,  28.00,  32.00, "kg"),
    ("Spinach",            25.00,  23.00,  27.00, "kg"),
    ("Cucumber",           12.00,  11.00,  13.00, "kg"),
    ("Bell Pepper",        40.00,  38.00,  42.00, "kg"),
    ("Mushroom",           60.00,  58.00,  65.00, "kg"),
    ("Zucchini",           20.00,  18.00,  22.00, "kg"),
    ("Eggplant",           22.00,  20.00,  24.00, "kg"),

    # Meat & Protein
    ("Chicken Breast",    180.00, 175.00, 190.00, "kg"),
    ("Ground Beef",       250.00, 245.00, 260.00, "kg"),
    ("Salmon",            350.00, 340.00, 360.00, "kg"),
    ("Tuna (Can)",         45.00,  42.00,  48.00, "piece"),

    # Dry Goods & Pantry
    ("Sugar",              45.00,  42.00,  48.00, "kg"),
    ("Salt",               10.00,   9.50,  11.00, "kg"),
    ("Black Pepper",       80.00,  75.00,  85.00, "piece"),
    ("Baking Powder",      20.00,  18.00,  22.00, "piece"),
    ("Yeast",              15.00,  14.00,  16.00, "piece"),
    ("Honey",             120.00, 115.00, 130.00, "piece"),
    ("Jam",                55.00,  52.00,  58.00, "piece"),
    ("Peanut Butter",      90.00,  85.00,  95.00, "piece"),
    ("Chocolate",          65.00,  60.00,  70.00, "piece"),
    ("Chips",              40.00,  38.00,  42.00, "piece"),
    ("Crackers",           30.00,  28.00,  32.00, "piece"),
    ("Cereal",             75.00,  70.00,  80.00, "piece"),

    # Cleaning & Household
    ("Dish Soap",          35.00,  32.00,  38.00, "piece"),
    ("Laundry Detergent", 120.00, 115.00, 130.00, "piece"),
    ("Bleach",             40.00,  38.00,  43.00, "piece"),
    ("Paper Towels",       45.00,  42.00,  48.00, "piece"),
    ("Toilet Paper",       80.00,  75.00,  85.00, "piece"),
    ("Garbage Bags",       30.00,  28.00,  33.00, "piece"),
    ("Sponge",             15.00,  14.00,  16.00, "piece"),
]


def get_connection():
    return sqlite3.connect(DB_PATH)


def _needs_rebuild() -> bool:
    with get_connection() as conn:
        tables = {r[0] for r in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()}
        if "market_prices" not in tables:
            return True
        cols = {r[1] for r in conn.execute("PRAGMA table_info(products)").fetchall()}
        return "unit" not in cols


def _drop_all():
    with get_connection() as conn:
        conn.executescript("""
            DROP TABLE IF EXISTS market_prices;
            DROP TABLE IF EXISTS history;
            DROP TABLE IF EXISTS products;
            DROP TABLE IF EXISTS markets;
        """)


def init_db():
    """
    Uygulama ilk açıldığında veya yapısal bir değişiklik gerektiğinde
    veritabanını, tabloları ve örnek ürün/fiyat verilerini oluşturur.
    """
    if _needs_rebuild():
        _drop_all()

    with get_connection() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS markets (
                id   INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT    NOT NULL UNIQUE
            );
            CREATE TABLE IF NOT EXISTS products (
                id   INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT    NOT NULL UNIQUE,
                unit TEXT    NOT NULL DEFAULT 'piece'
            );
            CREATE TABLE IF NOT EXISTS market_prices (
                market_id  INTEGER NOT NULL REFERENCES markets(id),
                product_id INTEGER NOT NULL REFERENCES products(id),
                price      REAL    NOT NULL,
                PRIMARY KEY (market_id, product_id)
            );
            CREATE TABLE IF NOT EXISTS history (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                items         TEXT    NOT NULL,
                total_a       REAL    NOT NULL,
                total_b       REAL    NOT NULL,
                total_c       REAL    NOT NULL,
                chosen_market TEXT    DEFAULT '',
                created_at    TEXT    DEFAULT (datetime('now','localtime'))
            );
        """)

        for name in MARKET_NAMES:
            conn.execute("INSERT OR IGNORE INTO markets (name) VALUES (?)", (name,))
        for name, *_, unit in PRODUCT_DATA:
            conn.execute(
                "INSERT OR IGNORE INTO products (name, unit) VALUES (?, ?)", (name, unit)
            )

        markets  = {r[1]: r[0] for r in conn.execute("SELECT id, name FROM markets")}
        products = {r[1]: r[0] for r in conn.execute("SELECT id, name FROM products")}

        for name, pa, pb, pc, _ in PRODUCT_DATA:
            pid = products[name]
            for market_name, price in zip(MARKET_NAMES, [pa, pb, pc]):
                mid = markets[market_name]
                conn.execute(
                    "INSERT OR IGNORE INTO market_prices (market_id, product_id, price) VALUES (?,?,?)",
                    (mid, pid, price),
                )
        conn.commit()


def get_products() -> list[tuple]:
    """
    Veritabanındaki tüm ürünleri ve bu ürünlerin 3 farklı marketteki
    fiyatlarını birleştirerek arayüzdeki tabloya sunmak üzere liste olarak döndürür.
    Returns: (id, name, price_A, price_B, price_C, unit)
    """
    with get_connection() as conn:
        return conn.execute("""
            SELECT p.id, p.name,
                   MAX(CASE WHEN m.name='Market A' THEN mp.price END),
                   MAX(CASE WHEN m.name='Market B' THEN mp.price END),
                   MAX(CASE WHEN m.name='Market C' THEN mp.price END),
                   p.unit
            FROM products p
            JOIN market_prices mp ON mp.product_id = p.id
            JOIN markets m ON m.id = mp.market_id
            GROUP BY p.id, p.name, p.unit
            ORDER BY p.name
        """).fetchall()


def get_market_totals(cart: list[tuple]) -> dict[str, float]:
    """
    Kullanıcının sepetindeki ürünleri (ID ve miktar) alarak, bu sepetin
    her bir markette toplam ne kadar tutacağını hesaplar.
    Girdi: [(product_id, qty), ...]
    Çıktı: {market_name: total_price}
    """
    totals = {name: 0.0 for name in MARKET_NAMES}
    if not cart:
        return totals
    with get_connection() as conn:
        for product_id, qty in cart:
            rows = conn.execute("""
                SELECT m.name, mp.price
                FROM market_prices mp
                JOIN markets m ON m.id = mp.market_id
                WHERE mp.product_id = ?
            """, (product_id,)).fetchall()
            for market_name, price in rows:
                if market_name in totals:
                    totals[market_name] += price * qty
    return totals


def save_history(items_summary: str, totals: dict, chosen_market: str = "") -> int:
    """
    Hesaplama yapıldığında sepetin özetini, market toplamlarını ve 
    en ucuz (seçilen) market bilgisini 'history' (geçmiş) tablosuna kaydeder.
    """
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO history (items, total_a, total_b, total_c, chosen_market) VALUES (?,?,?,?,?)",
            (
                items_summary,
                totals.get("Market A", 0),
                totals.get("Market B", 0),
                totals.get("Market C", 0),
                chosen_market,
            ),
        )
        conn.commit()
        return cursor.lastrowid


def get_history(limit: int = 10) -> list[tuple]:
    """
    Arayüzdeki 'Recent Calculations' (Geçmiş) bölümünde gösterilmek üzere
    geçmiş hesaplamaları veritabanından en yeniden en eskiye doğru çeker.
    Varsayılan olarak son 10 kaydı getirir.
    """
    with get_connection() as conn:
        return conn.execute(
            """SELECT id, items, total_a, total_b, total_c, chosen_market, created_at
               FROM history ORDER BY id DESC LIMIT ?""",
            (limit,),
        ).fetchall()


if __name__ == "__main__":
    init_db()
    print(f"{'Product':<20} {'Unit':<8} {'Market A':>10} {'Market B':>10} {'Market C':>10}")
    print("-" * 63)
    for _, name, pa, pb, pc, unit in get_products():
        print(f"{name:<20} {unit:<8} {pa:>10.2f} {pb:>10.2f} {pc:>10.2f}")
