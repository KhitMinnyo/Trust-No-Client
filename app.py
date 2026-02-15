from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/win', methods=['POST'])
def win_game():
    # Vulnerability: No server-side validation.
    # The server blindly trusts the client's request to this endpoint.
    return jsonify({
        "status": "success",
        "message": "Congratulations! You have successfully hacked the game.",
        "flag": "FLAG{CLIENT_SIDE_TRUST_IS_A_LIE}"
    })

if __name__ == '__main__':
    app.run(debug=True, port=8000)