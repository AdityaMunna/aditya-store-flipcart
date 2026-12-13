import os
import platform
from datetime import datetime
from flask import Flask, render_template_string

app = Flask(__name__)

BUILD_VERSION = "v1.0-ADITYA-STORE"

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Aditya Chopade Store | T-Shirts & Fashion</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', Roboto, Arial, sans-serif; }
        body { background-color: #f1f3f6; color: #212121; }

        .navbar {
            background: linear-gradient(90deg, #2874f0, #1b5ec9);
            color: white;
            padding: 12px 24px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 12px;
            position: sticky;
            top: 0;
            z-index: 100;
            box-shadow: 0 2px 8px rgba(0,0,0,0.15);
        }
        .brand-title { font-size: 22px; font-weight: 800; font-style: italic; }
        .brand-sub { font-size: 11px; color: #ffe500; font-weight: 600; }
        .search-box { flex: 1; max-width: 520px; display: flex; }
        .search-box input {
            width: 100%; padding: 10px 14px; border: none;
            border-radius: 4px 0 0 4px; outline: none; font-size: 14px;
        }
        .search-box button {
            background: #ffe500; color: #212121; border: none;
            padding: 0 18px; font-weight: 700; border-radius: 0 4px 4px 0; cursor: pointer;
        }
        .nav-actions { display: flex; align-items: center; gap: 18px; font-weight: 600; font-size: 14px; }
        .cart-badge {
            background: #ff6161; color: white; padding: 2px 8px;
            border-radius: 999px; font-size: 12px; margin-left: 4px;
        }

        .hero {
            background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 55%, #2874f0 100%);
            color: white; margin: 16px auto; max-width: 1240px; border-radius: 10px;
            padding: 28px 32px; display: flex; justify-content: space-between;
            align-items: center; flex-wrap: wrap; gap: 20px;
        }
        .hero-text h1 { font-size: 30px; margin-bottom: 8px; }
        .hero-text h1 span { color: #ffe500; }
        .hero-text p { color: #dbeafe; font-size: 15px; }
        .hero-pill {
            display: inline-block; background: rgba(255, 229, 0, 0.18);
            border: 1px solid #ffe500; color: #ffe500; padding: 5px 12px;
            border-radius: 999px; font-size: 12px; font-weight: 700; margin-bottom: 8px;
        }
        .hero-graphic {
            background: rgba(255,255,255,0.1); border: 2px dashed #ffe500;
            border-radius: 12px; padding: 18px 24px; text-align: center;
        }
        .hero-graphic .tee-icon { font-size: 46px; }
        .hero-graphic .watermark {
            font-weight: 800; font-size: 16px; color: #ffe500; margin-top: 6px; letter-spacing: 1px;
        }

        .categories {
            max-width: 1240px; margin: 0 auto 16px; background: white;
            padding: 12px 20px; border-radius: 8px; display: flex; gap: 10px; flex-wrap: wrap;
        }
        .cat-btn {
            padding: 8px 16px; border: 1px solid #d1d5db; background: #f8fafc;
            border-radius: 999px; cursor: pointer; font-weight: 600; font-size: 13px;
        }
        .cat-btn.active, .cat-btn:hover { background: #2874f0; color: white; border-color: #2874f0; }

        .container { max-width: 1240px; margin: 0 auto 30px; padding: 0 10px; }
        .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 18px; }
        .card {
            background: white; border-radius: 8px; padding: 16px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.08); display: flex; flex-direction: column; justify-content: space-between;
        }
        .tshirt-graphic {
            height: 170px; border-radius: 8px; display: flex; flex-direction: column;
            align-items: center; justify-content: center; color: white; margin-bottom: 12px; position: relative;
        }
        .tshirt-graphic .emoji { font-size: 58px; }
        .tshirt-graphic .print-text {
            font-size: 11px; font-weight: 800; background: rgba(0,0,0,0.45);
            padding: 3px 10px; border-radius: 4px; margin-top: 6px; letter-spacing: 0.8px;
        }
        .tag-badge {
            position: absolute; top: 8px; left: 8px; background: #ffe500; color: #111;
            font-size: 10px; font-weight: 800; padding: 2px 7px; border-radius: 4px;
        }
        .prod-brand { font-size: 12px; color: #878787; font-weight: 700; }
        .prod-title { font-size: 15px; font-weight: 600; margin: 4px 0 6px; }
        .rating {
            display: inline-block; background: #388e3c; color: white;
            font-size: 12px; font-weight: 700; padding: 2px 7px; border-radius: 4px; margin-bottom: 8px;
        }
        .price-row { display: flex; align-items: baseline; gap: 8px; margin-bottom: 10px; }
        .price { font-size: 18px; font-weight: 800; }
        .mrp { font-size: 13px; color: #878787; text-decoration: line-through; }
        .discount { font-size: 13px; color: #388e3c; font-weight: 700; }
        .sizes { display: flex; gap: 6px; margin-bottom: 12px; }
        .size-pill {
            border: 1px solid #cbd5e1; padding: 3px 9px; font-size: 12px;
            border-radius: 4px; cursor: pointer; font-weight: 600;
        }
        .size-pill.selected { border-color: #2874f0; background: #eff6ff; color: #2874f0; }
        .btn-row { display: flex; gap: 8px; }
        .btn-cart {
            flex: 1; background: #ff9f00; color: white; border: none;
            padding: 10px; border-radius: 4px; font-weight: 700; cursor: pointer;
        }
        .btn-buy {
            flex: 1; background: #fb641b; color: white; border: none;
            padding: 10px; border-radius: 4px; font-weight: 700; cursor: pointer;
        }
        #toast {
            position: fixed; bottom: 20px; right: 20px; background: #1e293b; color: #ffe500;
            padding: 12px 20px; border-radius: 8px; font-weight: 600; display: none; z-index: 200;
        }
        footer { background: #172337; color: #cbd5e1; text-align: center; padding: 18px; font-size: 13px; }
        footer span { color: #ffe500; font-weight: 700; }
    </style>
</head>
<body>
    <div class="navbar">
        <div class="brand">
            <div class="brand-title">ADITYA CHOPADE</div>
            <div class="brand-sub">Explore Fashion Plus</div>
        </div>
        <div class="search-box">
            <input type="text" id="searchInput" onkeyup="filterProducts()" placeholder="Search for T-Shirts, Graphic Tees, Polo...">
            <button onclick="filterProducts()">Search</button>
        </div>
        <div class="nav-actions">
            <div>Aditya Chopade</div>
            <div>Cart <span class="cart-badge" id="cartCount">0</span></div>
        </div>
    </div>

    <div class="hero">
        <div class="hero-text">
            <div class="hero-pill">CI/CD LIVE • {{ build_version }}</div>
            <h1><span>ADITYA CHOPADE</span> Exclusive T-Shirt Collection</h1>
            <p>Premium Cotton, DevOps Graphic Tees &amp; Oversized Fits — Deployed via Azure DevOps &amp; Docker.</p>
        </div>
        <div class="hero-graphic">
            <div class="tee-icon">Tee</div>
            <div class="watermark">ADITYA CHOPADE EDITION</div>
        </div>
    </div>

    <div class="categories">
        <button class="cat-btn active" onclick="setCategory('all', this)">All T-Shirts</button>
        <button class="cat-btn" onclick="setCategory('graphic', this)">Graphic Tees</button>
        <button class="cat-btn" onclick="setCategory('oversized', this)">Oversized Fit</button>
        <button class="cat-btn" onclick="setCategory('polo', this)">Classic Polo</button>
    </div>

    <div class="container">
        <div class="grid" id="productGrid"></div>
    </div>

    <div id="toast"></div>

    <footer>
        Designed &amp; Deployed by <span>Aditya Chopade</span> | Python {{ py_ver }} | Host: {{ hostname }} | Started: {{ start_time }}
    </footer>

    <script>
        const products = [
            { id: 1, name: "Aditya Chopade Signature DevOps Tee", category: "graphic", price: 499, mrp: 1299, rating: "4.6 ★", bg: "linear-gradient(135deg,#1e3a8a,#3b82f6)", print: "ADITYA CHOPADE • CLOUD", tag: "BESTSELLER" },
            { id: 2, name: "Midnight Black Oversized Street T-Shirt", category: "oversized", price: 649, mrp: 1499, rating: "4.5 ★", bg: "linear-gradient(135deg,#111827,#374151)", print: "AC STUDIO EDITION", tag: "TRENDING" },
            { id: 3, name: "Royal Blue Classic Collar Polo Tee", category: "polo", price: 599, mrp: 1399, rating: "4.4 ★", bg: "linear-gradient(135deg,#0369a1,#0ea5e9)", print: "ADITYA CHOPADE", tag: "TOP RATED" },
            { id: 4, name: "Code & Deploy Graphic Cotton T-Shirt", category: "graphic", price: 449, mrp: 1199, rating: "4.7 ★", bg: "linear-gradient(135deg,#065f46,#10b981)", print: "EAT • SLEEP • DEPLOY", tag: "HOT DEAL" },
            { id: 5, name: "Sunset Orange Drop-Shoulder Oversized", category: "oversized", price: 699, mrp: 1599, rating: "4.5 ★", bg: "linear-gradient(135deg,#9a3412,#f97316)", print: "ADITYA CHOPADE", tag: "NEW" },
            { id: 6, name: "Charcoal Grey Everyday Cotton Polo", category: "polo", price: 549, mrp: 1299, rating: "4.3 ★", bg: "linear-gradient(135deg,#334155,#64748b)", print: "AC PREMIUM", tag: "VALUE" }
        ];

        let currentCategory = "all";
        let cartItems = 0;
        const selectedSizes = {};

        function selectSize(prodId, size, el) {
            selectedSizes[prodId] = size;
            const parent = el.parentElement;
            parent.querySelectorAll('.size-pill').forEach(p => p.classList.remove('selected'));
            el.classList.add('selected');
        }

        function addToCart(name, id) {
            const size = selectedSizes[id] || "L";
            cartItems++;
            document.getElementById("cartCount").innerText = cartItems;
            showToast(`Added "${name}" (Size: ${size}) to Cart!`);
        }

        function buyNow(name, id) {
            const size = selectedSizes[id] || "L";
            showToast(`Order Placed for "${name}" (Size: ${size}) — Aditya Chopade Store!`);
        }

        function showToast(msg) {
            const t = document.getElementById("toast");
            t.innerText = msg;
            t.style.display = "block";
            setTimeout(() => { t.style.display = "none"; }, 2800);
        }

        function setCategory(cat, btn) {
            currentCategory = cat;
            document.querySelectorAll('.cat-btn').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            filterProducts();
        }

        function filterProducts() {
            const query = document.getElementById("searchInput").value.toLowerCase();
            const grid = document.getElementById("productGrid");
            grid.innerHTML = "";

            products
                .filter(p => (currentCategory === "all" || p.category === currentCategory) && p.name.toLowerCase().includes(query))
                .forEach(p => {
                    const disc = Math.round(((p.mrp - p.price) / p.mrp) * 100);
                    grid.innerHTML += `
                        <div class="card">
                            <div>
                                <div class="tshirt-graphic" style="background: ${p.bg};">
                                    <span class="tag-badge">${p.tag}</span>
                                    <div class="emoji">T-SHIRT</div>
                                    <div class="print-text">${p.print}</div>
                                </div>
                                <div class="prod-brand">ADITYA CHOPADE ORIGINALS</div>
                                <div class="prod-title">${p.name}</div>
                                <div class="rating">${p.rating}</div>
                                <div class="price-row">
                                    <span class="price">₹${p.price}</span>
                                    <span class="mrp">₹${p.mrp}</span>
                                    <span class="discount">${disc}% off</span>
                                </div>
                                <div class="sizes">
                                    <span class="size-pill" onclick="selectSize(${p.id},'S',this)">S</span>
                                    <span class="size-pill" onclick="selectSize(${p.id},'M',this)">M</span>
                                    <span class="size-pill selected" onclick="selectSize(${p.id},'L',this)">L</span>
                                    <span class="size-pill" onclick="selectSize(${p.id},'XL',this)">XL</span>
                                </div>
                            </div>
                            <div class="btn-row">
                                <button class="btn-cart" onclick="addToCart('${p.name}', ${p.id})">ADD TO CART</button>
                                <button class="btn-buy" onclick="buyNow('${p.name}', ${p.id})">BUY NOW</button>
                            </div>
                        </div>
                    `;
                });
        }

        filterProducts();
    </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        HTML_PAGE,
        build_version=BUILD_VERSION,
        py_ver=platform.python_version(),
        hostname=os.uname().nodename,
        start_time=datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
