from flask import Flask,render_template

app=Flask(__name__)#flask storing in a variable as a object

@app.route("/")#rendering template page
def home():
    return render_template("index.html")

if __name__=="__main__":
    app.run(debug=True)
    
    
    

'''@app.route("/")#work in html
def home():
    return """
<html>
<head><title>Learning Flask</title></head>
<body>
<h1>
Ayushi
</h1></body>
</html>"""
'''