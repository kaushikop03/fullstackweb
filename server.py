from flask import Flask, request, jsonify , render_template

app = Flask(__name__)

@app.route('/')

def home_page():

    return render_template('index.html', first_name = 'Sukant')

@app.route('/about')

def about_page():

    return render_template('about.html')

@app.route('/contact')

def contact_page():

    return render_template('contact.html')

@app.route('/form')

def form_page():

    return render_template('form-page.html')

@app.post('/create-account')

def create_account():

    first_name = request.form.get('first_name')

    last_name = request.form.get('last_name')

    return render_template('account-created.html', first_name = first_name, last_name = last_name) 

def form_page():

    return render_template('form-page.html')

@app.route("/about")
def about():
    return "About Page"

@app.route("/helloom")
def contact():
    return "Hello Omparkash Kaushikgit"

@app.route("/services")
def services():
    return "Services Page"

@app.route("/profileom")
def profile():
    return "Profile Page for om kaushik"

@app.route("/broken")
def broken():
    return "Broken Code"

if __name__ == '__main__':

    app.run(debug=True, host='127.0.0.1',port=3000)