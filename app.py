from flask import Flask
from uuid import UUID

app=Flask(__name__)#flask storing in a variable as a object

@app.route("/")#Static Route
def home():
    return "Hello World"

@app.route("/user/<int:id>")# int converter
def user(id):
    return f"USER ID: {id}"

@app.route("/price/<float:id>")# float converter
def price(id):
    return f"PRICE: {id}"

@app.route("/customer/<string:name>")# string converter
def customer(name):
    return f"USER NAME: {name}"

@app.route("/files/<path:file_path>")# path converter
def files(file_path):
    return file_path 

@app.route("/student/<uuid:user_id>")# uuid converter
def student(user_id):
    return str(user_id)

if __name__=="__main__":
    app.run(debug=True)