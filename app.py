
from flask import Flask, render_template

app = Flask(__name__)

# Food items for the initial homepage
foods = [
    {
        "id": 1,
        "name": "Chicken Biryani",
        "price": 180,
        "category": "Biryani",
        "image": "https://images.unsplash.com/photo-1563379091339-03246963d96c?w=600"
    },
    {
        "id": 2,
        "name": "Cheese Pizza",
        "price": 220,
        "category": "Pizza",
        "image": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=600"
    },
    {
        "id": 3,
        "name": "Classic Burger",
        "price": 120,
        "category": "Burger",
        "image": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=600"
    },
    {
        "id": 4,
        "name": "Masala Dosa",
        "price": 90,
        "category": "South Indian",
        "image": "https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=600"
    }
]

@app.route("/")
def home():
    return render_template("index.html", foods=foods)

if __name__ == "__main__":
    app.run(debug=True)
