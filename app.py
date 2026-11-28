from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    """ This function handles the index rendering."""
    return render_template('index.html')

@app.errorhandler(404)
def page_not_found(e):
    """ This function it the Error handler.

    Args:
        e: The HTTP 404 error raised by Flask.

    Returns:
        str: with error message
    """
    return "404- You lost baby gurl?", 404
    

if __name__ == "__main__":
    app.run(debug=True, port=8082)

