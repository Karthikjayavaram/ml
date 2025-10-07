from flask import Flask,render_template,request,redirect,url_for

app = Flask(__name__)

@app.route('/')
def function():
    return "Welcome to Home page bro"

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/form',methods=['GET','POST'])
def form():
    if request.method == 'POST':
       userName = request.form['name']
       return f"Hello {userName}"
    return render_template("form.html")

@app.route('/submit',methods=['GET','POST'])
def submit():
    if request.method == 'POST':
       userName = request.form['name']
       return f"Hello {userName}"
    return render_template("form.html")

@app.route('/success/<int:marks>')
def success(marks):
    res=""
    if marks>70:
        res+="passed"
    else:
        res+="failed"
    return render_template("success.html",results=res)

@app.route('/successif/<int:marks>')
def successif(marks):
    return render_template("success1.html",results=marks)

@app.route('/successloop/<int:marks>')
def successloop(marks):
    res=""
    if marks>70:
        res+="passed"
    else:
        res+="failed"
    details={'res':res,'marks':marks}
    return render_template("index2.html",results=details)

@app.route('/submit_results',methods=['GET','POST'])
def submit_results():
    total_score=0
    if request.method=='POST':
        c=int(request.form['C'])
        java=int(request.form['java'])
        total_score=c+java
    else:
      return render_template("get_result.html")
    return redirect(url_for('successif',marks=total_score))

if __name__ == "__main__":
    app.run(debug=True)


