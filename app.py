#below we import a flask module 
from flask import *



#below we create a web server and give it a name
app = Flask(__name__)
#define the home route
@app.route("/api/home")
def home():
    return jsonify({"message":"welcome to API home route"})
#calculator route
@app.route("/api/calc",methods=["POST"])
def calculator():
    if request.method==("POST"):
        number1=request.form["number1"]
        number2=request.form["number2"]
        sum = int(number1) + int(number2)
        return jsonify("the answer is :",sum)


#calculator
@app.route("/api/multiple",methods=["POST"])
def simpleintrest():
    if request.method==("POST"):
       number1=request.form["number1"]
       number2=request.form["number2"]
       number3=request.form["number3"]
       product=int(number1)*int(number2)*int(number3)/100
       return jsonify("the answeris:",product)

       #area of the rectangle
@app.route("/api/rectangle",methods=["POST"])
def area():
    if request.method=="POST":
        length=request.form["length"]
        width=request.form["width"]
        product=int(length)*int(width)
        return jsonify("the answer is:",product)
#run your web server application
app.run(debug=True)