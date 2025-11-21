from flask import Flask, request, redirect, url_for, send_from_directory
import os

app = Flask(__name__)
app.secret_key = 'c3aed6b19f2e91551d6cec95e4120d868e0ed7c66147b4caedfe6c91bff350e3'  

@app.route('/')
def index():
    
    with open('index.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/style.css')
def css():
   
    return send_from_directory('.', 'style.css', mimetype='text/css')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
      
        print(f"Contact form submitted: {name} ({email}) - {message}")
       
        return redirect(url_for('index') + '?success=true')
   
    with open('index.html', 'r', encoding='utf-8') as f:
        return f.read()

if __name__ == '__main__':
    app.run(debug=True, port=9098)