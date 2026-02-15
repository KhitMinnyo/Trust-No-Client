from flask import Flask, render_template, jsonify, session
import time
import os

app = Flask(__name__)
# A secret key is required to use Flask sessions securely
app.secret_key = os.urandom(24) 

@app.route('/secure')
def index_secure():
    # Reset game state when loading the page
    session.clear()
    return render_template('index.html')

@app.route('/api/secure/start', methods=['POST'])
def start_game():
    # Initialize the game state ON THE SERVER
    session['start_time'] = time.time()
    session['clicks'] = 0
    return jsonify({"status": "started"})

@app.route('/api/secure/click', methods=['POST'])
def register_click():
    # Register each click ON THE SERVER
    if 'start_time' not in session:
        return jsonify({"error": "Game not started"}), 400
    
    # Check if time is up (10 seconds limit + 1 second buffer for network latency)
    elapsed_time = time.time() - session['start_time']
    if elapsed_time > 11:
        return jsonify({"error": "Time is up!"}), 400
        
    session['clicks'] += 1
    return jsonify({"clicks": session['clicks']})

@app.route('/api/secure/win', methods=['POST'])
def win_game():
    # Validation happens ON THE SERVER, not trusting the client
    if 'clicks' not in session or 'start_time' not in session:
        return jsonify({"error": "Invalid game state."}), 400

    elapsed_time = time.time() - session['start_time']
    clicks = session['clicks']

    # Final Verification
    if clicks >= 100 and elapsed_time <= 11:
        return jsonify({
            "status": "success",
            "message": "Legitimate win verified by server!",
            "flag": "FLAG{SERVER_SIDE_VALIDATION_ROCKS}"
        })
    else:
        # If a bookmarklet tries to call /api/secure/win without actual clicks
        return jsonify({
            "error": "Cheat detected. Insufficient clicks or invalid time.",
            "server_clicks_counted": clicks
        }), 403

if __name__ == '__main__':
    app.run(debug=True, port=8000)