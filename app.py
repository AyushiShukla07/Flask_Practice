from flask import Flask,render_template

app=Flask(__name__)#flask storing in a variable as a object

@app.route("/")#rendering dynamic data
def home():
    name="Ayushi"
    course="flask"
    city="delhi"
    age=28
    return render_template("index.html",name=name,course=course,city=city,age=age)

if __name__=="__main__":
    app.run(debug=True)
    
    
    

