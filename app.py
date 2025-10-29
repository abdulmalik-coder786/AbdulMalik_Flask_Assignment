from flask import Flask,render_template,request
app =Flask(__name__)

@app.route('/login',methods =['GET','POST' ])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if not username or not password:
            return "<h3 style = 'color:red;'>Error:Username or password is missing please fill both feilds</h3>!"
        else:
            return f"<h2>Welcome, {username} !"
    return render_template('login.html')
@app.route('/feedback',methods=['GET','POST'])
def feedback():
    if request.method =='POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        if not name or not email or not message:
            return "<h3 style ='color:red;'>Error:Please fill all the fields!</h3>"
        return f"""<h3>Feedback recieved!</h3>
        <p><b>Name:</b>{name}
        <p><b>Email:</b>{email}
        <p><b>Message:</b>{message}</p>"""


    return render_template('feedback.html')
@app.route('/submit',methods =['GET','POST'])
def submit():
    if request.form.method == 'POST':
        return "<h3>You used post method - data submitted successfully!</h3> "
    else:
        return "<h3>You used get method - please fill and submit the form</h3>"

if __name__ == '__main__':
    app.run(debug=True)
