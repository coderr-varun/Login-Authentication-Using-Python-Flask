from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)
app.secret_key = "secret123"



app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///user.db" # PATH OF DB..ANd it is value deni pde
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app) #db will include ino ur app

#  Models
class User(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(200), nullable=False) # ye field kabhi khali nh hga
    password = db.Column(db.String(250), nullable=False)
    tasks = db.relationship('Task', backref='user', lazy=True)



with app.app_context(): # code run hte hi db form hga 
    db.create_all()

# Routes
@app.route('/')
def home():
    return render_template("index.html")

@app.route('/register', methods=["GET", "POST"])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])

        user = User(username=username, password=password)
        db.session.add(user)
        db.session.commit()

        return redirect("/login")

    return render_template("Register.html")

@app.route('/login', methods=["GET", "POST"])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first() #pehla user mle usee return kro..

        if user and check_password_hash(user.password, password):
            session['user_id'] = user.sno
            return redirect("/dashboard")

        return render_template("login.html", error="Invalid Credentials")

    return render_template("login.html")

@app.route('/logout')
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)