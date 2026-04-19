@app.route("/food32", methods=["GET", "POST"])
def food32():

    if request.method == "POST":

        food = request.form.get("food")
        price = request.form.get("price")

        return render_template(
            "result32.html",
            food=food,
            price=price
        )

    return render_template("index32.html")
