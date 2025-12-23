import os

os.makedirs("output", exist_ok=True)

# Step 1: Sample trending product
product_name = "Wireless Bluetooth Earbuds"

# Step 2: SEO Keywords
keywords = [
    "best wireless earbuds",
    "bluetooth earbuds",
    "noise cancelling earbuds",
    "earbuds for music"
]

# Step 3: Generate SEO blog
blog_content = f"""
# {product_name}

The {product_name} is one of the {keywords[0]} available in the market today.
These {keywords[1]} provide excellent sound quality, long battery life,
and premium design.

If you are searching for {keywords[2]}, this product is an ideal choice.
It is perfect for users who love music and need {keywords[3]} for daily use.

Overall, the {product_name} offers great value and performance at an affordable price.
"""

# Step 4: Save blog
with open("output/blog.md", "w") as f:
    f.write(blog_content)

print("✅ SEO Blog Generated Successfully")
