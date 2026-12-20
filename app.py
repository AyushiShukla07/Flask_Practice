from flask import Flask

app=Flask(__name__)#flask storing in a variable as a object

@app.route("/")#Static Route
def home():
    return "Hello World"

@app.route("/about")#Static Route
def about():
    return "Welcome to About Page"

@app.route("/users")
def users():
    return "Welcome to User Page"

@app.route("/user/<name>")#Dynamic Route
def user(name):
    return f"Hello {name}"

@app.route("/student/<name>/<course>")#Multiple Dynamic Route
def student(name,course):
    return f"Hello {name} is learning {course}"

if __name__=="__main__":
    app.run(debug=True)