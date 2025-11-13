from flask import Flask, render_template_string
app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
<title>Flask Docker App</title>
<style>
body {
    background: linear-gradient(to right, #00c6ff, #0072ff);
    color: white;
    text-align: center;
    font-family: Arial;
    padding-top: 100px;
}
</style>
</head>
<body>
    <h1>Welcome to Flask + Docker!</h1>
    <p>This app runs inside a Docker container.</p>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
