from flask import Flask, render_template, request, redirect

app = Flask(__name__)
reviews = []

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        review = {
            "name": request.form["name"],
            "rating": request.form["rating"],
            "favorite_part": request.form["favorite_part"],
            "would_recommend": request.form["would_recommend"],
            "comments": request.form["comments"]
        }
        reviews.append(review)
        return redirect("/")
    return render_template("tourist.html", reviews=reviews)

if __name__ == "__main__":
    app.run(debug=True)