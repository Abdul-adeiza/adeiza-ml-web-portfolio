from flask import Flask, render_template, url_for, request, redirect
import os
import csv

app = Flask(__name__)


@app.route('/')
def home():
    return render_template("index.html")

'''
def write_to_file(data):
    with open('database.txt', mode='a', encoding='utf-8') as database_file:
        email = data['email']
        subject = data['subject']
        message = data['message']
        file = database_file.write(f"\n{email},{subject},{message}")
'''


def write_to_file(data):
    base = os.path.dirname(__file__)            # folder where your script lives
    path = os.path.join(base, 'database.txt')   # full path to file
    email = data.get('email', '')
    subject = data.get('subject', '')
    message = data.get('message', '')
    with open(path, mode='a', encoding='utf-8') as database_file:
        database_file.write(f"{email},{subject},{message}\n")


def write_to_csv(data):
    base = os.path.dirname(__file__)            # folder where your script lives
    path = os.path.join(base, 'database.csv')   # full path to file
    email = data.get('email', '')
    subject = data.get('subject', '')
    message = data.get('message', '')
    with open(path, mode='a', encoding='utf-8', newline='') as database_csv:
        csv_writer = csv.writer(database_csv, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)
        csv_writer.writerow([email,subject,message])


@app.route('/submit_form', methods=['POST', 'GET'])
def submit_form():
    if request.method == 'POST':
        try:
            data = request.form.to_dict()
            write_to_csv(data)
            return redirect('/thankyou.html')
        except:
            return "did not save to database"
    else:
        return 'something went wrong. Try agaian'


@app.route("/<string:page_name>")
def html_page(page_name):
    return render_template(page_name)
