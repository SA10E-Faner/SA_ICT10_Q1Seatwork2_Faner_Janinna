from js import document

# Store Info
brand_name = "Minimal Threads"
owner_name = "Curated by Janinna Faner"
year_since = 2025

# Products
products = [
    {"name": "Flowy Pants", "price": 1800, "stock": 15, "img": "https://i.pinimg.com/1200x/cc/68/9b/cc689b58390cc8782e7065642dc2ec0d.jpg", "badge": "New"},
    {"name": "Beige Corset Shirt", "price": 2900, "stock": 10, "img": "https://i.pinimg.com/1200x/23/24/f0/2324f0b35f465846da5acf84dfa9df3a.jpg", "badge": "Limited"},
    {"name": "Minimalist Pumps", "price": 3500, "stock": 12, "img": "https://i.pinimg.com/1200x/cd/17/5c/cd175c3ce6143bf3e07f7bfd6212cd94.jpg", "badge": "New"},
    {"name": "Classic Heels", "price": 3500, "stock": 5, "img": "https://i.pinimg.com/1200x/73/79/07/73790784ec4ed071187eb8808aa6798c.jpg", "badge": "Limited"},
]

# Opening Hours
business_hours = ("10:00 AM", "10:00 PM")

# Store Info
document.getElementById("name1").innerHTML = brand_name
document.getElementById("owner").innerHTML = f"Owner: {owner_name}"
document.getElementById("since").innerHTML = f"Since {year_since}"
document.getElementById("openingHours").innerHTML = f"Open: {business_hours[0]} - {business_hours[1]}"

# Generate Product Cards with overlay
product_html = ""
for p in products:
    badge_html = f"<div class='badge'>{p['badge']}</div>" if p['badge'] else ""
    product_html += f"""
    <div class='product-card' data-aos='fade-up'>
        <img src='{p['img']}' alt='{p['name']}'>
        {badge_html}
        <div class='product-overlay'>
            <div class='product-name'>{p['name']}</div>
            <div class='price'>₱{p['price']:.2f}</div>
            <div class='stock'>{p['stock']} in stock</div>
            <div>
                <button class='view-btn'>View Details</button>
                <button class='add-btn'>Add to Cart</button>
            </div>
        </div>
    </div>
   """
    

document.getElementById("products").innerHTML = product_html
