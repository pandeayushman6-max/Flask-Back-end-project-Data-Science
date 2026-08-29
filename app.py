from flask import Flask,render_template,request
from flask import redirect,url_for,session
from db import Database as db

app=Flask(__name__);
dbobj=db();

@app.route('/')
def index():
    user="Ayushman";
    return render_template('login.html');

@app.route('/register')
def about():
    return render_template('register.html');

@app.route("/contact")
def contact():
    return "This is the contact page"

@app.route('/perform_registration',methods=["GET","POST"])
def perform_registration():
    if request.method=="POST":
        username=request.form.get("username");
        email=request.form.get("email");
        password=request.form.get("password");
        
        response = dbobj.insert(username,email,password);
        if(response==1):

            #Redirect to login page and show Registration succesful
            registration_status="Registration Sucessful"
            return render_template('login.html',status=registration_status)

        else:
            registration_status="Email Already Exists"
            return render_template('register.html',status=registration_status)
    else:
        return "HI";

@app.route('/perform_login',methods=["GET"])
def perform_login():
    if(request.method=="GET"):
        username=request.args.get("username");
        password=request.args.get("password");
        email=request.args.get("email");

        response= dbobj.login(username,email,password)
        if response==1:
            session['logged_in']=1;
            return redirect(url_for('profilePage'))
    else:
        return  "Hello";   


@app.route('/ProfilePage') 
def profilePage():
    if session['logged_in']==1:
        return render_template('profile.html');
    return redirect(url_for(index))


@app.route('/ner')
def NerPage():
    return render_template('ner.html');


@app.route('/perform_ner',methods=["GET","POST"])
def nerApp():
    text=request.form.get("ner");

    #DO NER OPERATION BY CALLING A API

app.run(port=5000,debug=True);
print(__name__);