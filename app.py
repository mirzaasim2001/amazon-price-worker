from flask import Flask, jsonify
from amazon_price import get_amazon_price
from supabase import create_client
import os

app = Flask(__name__)

supabase = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)

@app.route("/update-prices", methods=["POST"])
def update_prices():

    products = (
        supabase.table("products")
        .select("id, link")
        .execute()
        .data
    )

    updated = 0

    for p in products:
        price = get_amazon_price(p["link"])
        if price:
            supabase.table("products").update({
                "price": price
            }).eq("id", p["id"]).execute()
            updated += 1

    return jsonify({
        "status": "success",
        "updated": updated
    })

if __name__ == "__main__":
    app.run()
