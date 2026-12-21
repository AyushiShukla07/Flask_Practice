from flask import Flask,render_template

app=Flask(__name__)#flask storing in a variable as a object

@app.route("/")#rendering dynamic data
def home():
    first_name="Ayushi"
    last_name="Shukla"
    course={
    "flask",
    "python",
    "Django",
    "FastAPI"
    }
    city="delhi"
    price=500
    return render_template("index.html",
                           first_name=first_name,
                           last_name=last_name,
                           course=course,
                           city=city,
                           price=price)

if __name__=="__main__":
    app.run(debug=True)
    
    
    

