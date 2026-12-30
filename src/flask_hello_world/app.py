# imports
from flask import Flask

# create a flask app
app = Flask(__name__)

# default route
@app.get("/")
def hello_world():
    return "Hello, World!"

# run the app
def main():
    app.run(host="0.0.0.0", port=5000)

# run the app
if __name__ == "__main__":
    main()
