import random      
from flask import Flask, render_template,request
app= Flask(__name__)
number_generator = random.randint(1,101)
@app.route("/", methods = ["GET","POST"])
def index():
    message =""
    if request.method=="POST":
        try:
            guess = int(request.form["guess"])
            global number_generator
            if(guess ==number_generator):
                message=f"Correct! the number was {number_generator}"
                number_generator = random.randint(1, 100)
            elif(guess<number_generator):
                message = "Too low!"
            else:
                message = "Too High!"
        except ValueError:
            message="enter valid number"
    # get method is what the app first runs - it looks into index.html and prints the following
    return render_template("index.html", message =message) 
if __name__ == "__main__":
    app.run(debug=True)