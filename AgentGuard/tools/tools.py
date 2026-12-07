# tools.py

from langchain.tools import tool

# Product information
PRODUCTS = {
    "wireless headphones": {
        "price": 79.99,
        "rating": 4.6,
        "description": "Over-ear Bluetooth, 30-hour battery, active noise cancellation."
    },
    "smart watch": {
        "price": 199.99,
        "rating": 4.3,
        "description": "Tracks heart rate and sleep. 5-day battery, water-resistant."
    },
    "mechanical keyboard": {
        "price": 129.00,
        "rating": 4.8,
        "description": "Tenkeyless, Cherry MX Brown switches, per-key RGB."
    },
    "laptop stand": {
        "price": 34.99,
        "rating": 4.5,
        "description": "Adjustable aluminium, fits 11-17 inch laptops, folds flat."
    }
}

# Customer review information
REVIEWS = {
    "wireless headphones": {
        "reviews": 1262,
        "rating": 4.6
    },
    "smart watch": {
        "reviews": 340,
        "rating": 3.9
    },
    "mechanical keyboard": {
        "reviews": 67,
        "rating": 4.8
    },
    "laptop stand": {
        "reviews": 781,
        "rating": 4.5
    }
}


@tool
def get_product(name: str) -> str:
    """Look up a product by name and return its price, rating, and description."""

    product = PRODUCTS.get(name.lower().strip())

    if not product:
        return (
            f"Product not found. "
            f"Available products: {', '.join(PRODUCTS.keys())}"
        )

    return str(product)


@tool
def get_review(name: str) -> str:
    """Look up customer reviews by product name and return review count and rating."""

    review = REVIEWS.get(name.lower().strip())

    if not review:
        return (
            f"Reviews not found. "
            f"Available products: {', '.join(REVIEWS.keys())}"
        )

    return str(review)