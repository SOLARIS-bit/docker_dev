from flask import Flask, render_template, request, url_for, redirect # <-- Added 'redirect'
from pymongo import MongoClient
import socket

# Mongo Settings
client = MongoClient('db', 27017)
db = client.test_database
collection = db.test_collection
posts = db.posts

# Initialize the Flask application
app = Flask(__name__)

# Define a route for the default URL, which loads the form
@app.route('/')
def form():
  # FIX: Fetch the last 10 messages, newest first
  # The 'messages' variable is now a list of dictionary objects.
  messages_cursor = posts.find().sort('_id', -1).limit(10)
  messages_list = list(messages_cursor) # Convert cursor to a list for easier template iteration
  
  if len(messages_list) > 0:
    # Pass the list of message documents to the template
    return render_template('form_submit.html', messages=messages_list, hostname=socket.gethostname())
  else:
    # Pass an empty list and a custom message if no posts are found
    return render_template('form_submit.html', messages=[], placeholder="There are no messages :)", hostname=socket.gethostname())

@app.route('/chat/', methods=['POST'])
def chat():
    message=request.form['message']
    posts.insert_one(dict(message=message))
    # Redirect back to the form route to show the updated list
    return redirect(url_for('form'))

if __name__ == '__main__':
  app.run( 
        host="0.0.0.0",
        port=int("4082"),
        debug=True,
  )