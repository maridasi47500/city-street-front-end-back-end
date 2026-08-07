from flask import Flask, render_template, request, session
import os
from yourappdb import query_db, get_db
from flask import g

app = Flask(__name__)
app.secret_key="any string"
def init_db():
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()
init_db()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route("/")
def hello_world():
    user = query_db('select * from contacts')
    the_username = "anonyme"
    one_user = query_db('select * from contacts where first_name = ?',
                [the_username], one=True)
    return render_template("hey.html", users=user, one_user=one_user, the_title="my title")
@app.route("/add_one_country", methods=["GET","POST"])
def add_one_country():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into country (name) values (:name)",hey)
        user = query_db('select * from country')

        return render_template("countryform.html", countrys=user, one_user=one_user, the_title="add new country")


    user = query_db('select * from country')
    one_user = query_db("select * from country limit 1", one=True)
    return render_template("countryform.html", countrys=user, one_user=one_user, the_title="add new country")

@app.route("/add_one_city", methods=["GET","POST"])
def add_one_city():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslescountry= query_db("select * from country")

        one_user = query_db("insert into city (country_id,name) values (:country_id,:name)",hey)
        user = query_db('select * from city')

        return render_template("cityform.html", citys=user, one_user=one_user, the_title="add new city", touslescountry=touslescountry)


    touslescountry= query_db("select * from country")

    user = query_db('select * from city')
    one_user = query_db("select * from city limit 1", one=True)
    return render_template("cityform.html", citys=user, one_user=one_user, the_title="add new city", touslescountry=touslescountry)

@app.route("/add_one_street", methods=["GET","POST"])
def add_one_street():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslescity= query_db("select * from city")

        one_user = query_db("insert into street (city_id,name) values (:city_id,:name)",hey)
        user = query_db('select * from street')

        return render_template("streetform.html", streets=user, one_user=one_user, the_title="add new street", touslescity=touslescity)


    touslescity= query_db("select * from city")

    user = query_db('select * from street')
    one_user = query_db("select * from street limit 1", one=True)
    return render_template("streetform.html", streets=user, one_user=one_user, the_title="add new street", touslescity=touslescity)

@app.route("/add_one_shop", methods=["GET","POST"])
def add_one_shop():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesstreet= query_db("select * from street")

        one_user = query_db("insert into shop (street_id,name,description) values (:street_id,:name,:description)",hey)
        user = query_db('select * from shop')

        return render_template("shopform.html", shops=user, one_user=one_user, the_title="add new shop", touslesstreet=touslesstreet)


    touslesstreet= query_db("select * from street")

    user = query_db('select * from shop')
    one_user = query_db("select * from shop limit 1", one=True)
    return render_template("shopform.html", shops=user, one_user=one_user, the_title="add new shop", touslesstreet=touslesstreet)

@app.route("/add_one_backendsecret", methods=["GET","POST"])
def add_one_backendsecret():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesshop= query_db("select * from shop")

        one_user = query_db("insert into backendsecret (shop_id,content) values (:shop_id,:content)",hey)
        user = query_db('select * from backendsecret')

        return render_template("backendsecretform.html", backendsecrets=user, one_user=one_user, the_title="add new backendsecret", touslesshop=touslesshop)


    touslesshop= query_db("select * from shop")

    user = query_db('select * from backendsecret')
    one_user = query_db("select * from backendsecret limit 1", one=True)
    return render_template("backendsecretform.html", backendsecrets=user, one_user=one_user, the_title="add new backendsecret", touslesshop=touslesshop)

@app.route("/add_one_frontendsecret", methods=["GET","POST"])
def add_one_frontendsecret():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesshop= query_db("select * from shop")

        one_user = query_db("insert into frontendsecret (shop_id,content) values (:shop_id,:content)",hey)
        user = query_db('select * from frontendsecret')

        return render_template("frontendsecretform.html", frontendsecrets=user, one_user=one_user, the_title="add new frontendsecret", touslesshop=touslesshop)


    touslesshop= query_db("select * from shop")

    user = query_db('select * from frontendsecret')
    one_user = query_db("select * from frontendsecret limit 1", one=True)
    return render_template("frontendsecretform.html", frontendsecrets=user, one_user=one_user, the_title="add new frontendsecret", touslesshop=touslesshop)

@app.route("/add_one_joboffer", methods=["GET","POST"])
def add_one_joboffer():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesshop= query_db("select * from shop")

        one_user = query_db("insert into joboffer (shop_id,title,description) values (:shop_id,:title,:description)",hey)
        user = query_db('select * from joboffer')

        return render_template("jobofferform.html", joboffers=user, one_user=one_user, the_title="add new joboffer", touslesshop=touslesshop)


    touslesshop= query_db("select * from shop")

    user = query_db('select * from joboffer')
    one_user = query_db("select * from joboffer limit 1", one=True)
    return render_template("jobofferform.html", joboffers=user, one_user=one_user, the_title="add new joboffer", touslesshop=touslesshop)

@app.route("/add_one_user", methods=["GET","POST"])
def add_one_user():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslescountry= query_db("select * from country")

        one_user = query_db("insert into user (username,country_id,phone,email,password) values (:username,:country_id,:phone,:email,:password)",hey)
        user = query_db('select * from user')

        last_user = query_db("select * from user where email = ? and password = ?",[hey["email"], hey["password"]], one=True)
        session["current_user_id"]=last_user["id"]
        for x in ['username','country_id','phone','email','password']:
            session[x]=hey[x]


        return render_template("userform.html", users=user, one_user=one_user, the_title="add new user", touslescountry=touslescountry)


    touslescountry= query_db("select * from country")

    user = query_db('select * from user')
    one_user = query_db("select * from user limit 1", one=True)
    return render_template("userform.html", users=user, one_user=one_user, the_title="add new user", touslescountry=touslescountry)


@app.route("/user_sign_out", methods=["GET","POST"])
def user_sign_out():
    if request.method == 'POST':
        session["current_user_id"]=""
        for x in ['username','country_id','phone','email','password']:
            session[x]=""
        return redirect("/")


@app.route("/user_log_in", methods=["GET","POST"])
def user_login():
    if request.method == 'POST':
        hey=request.form
        last_user = query_db("select * from user where email = ? and password = ?",[hey["email"], hey["password"]], one=True)
        try:
            session["current_user_id"]=last_user["id"]
            for x in ['username','country_id','phone','email','password']:
                session[x]=hey[x]
        except:
            return render_template("userlogin.html")
    return render_template("userlogin.html")
@app.route("/add_one_jobofferapply", methods=["GET","POST"])
def add_one_jobofferapply():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesuser= query_db("select * from user")

        touslesjoboffer= query_db("select * from joboffer")

        one_user = query_db("insert into jobofferapply (user_id,joboffer_id,lettercontent,resume) values (:user_id,:joboffer_id,:lettercontent,:resume)",hey)
        user = query_db('select * from jobofferapply')

        return render_template("jobofferapplyform.html", jobofferapplys=user, one_user=one_user, the_title="add new jobofferapply", touslesuser=touslesuser, touslesjoboffer=touslesjoboffer)


    touslesuser= query_db("select * from user")

    touslesjoboffer= query_db("select * from joboffer")

    user = query_db('select * from jobofferapply')
    one_user = query_db("select * from jobofferapply limit 1", one=True)
    return render_template("jobofferapplyform.html", jobofferapplys=user, one_user=one_user, the_title="add new jobofferapply", touslesuser=touslesuser, touslesjoboffer=touslesjoboffer)

