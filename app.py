from flask import Flask,request

app=Flask(__name__)#flask storing in a variable as a object

@app.route("/search")#Read Query Parameters and Default parameters
def search():
    name= request.args.get("name","Guest")
    course= request.args.get("course","Unknown")
    #return f"Hello {name}"
    return f"{name} is learning {course}"


if __name__=="__main__":
    app.run(debug=True)