
# Trust-No-Client 🕵️‍♂️

_A practical mini-game lab demonstrating the dangers of Client-Side Trust._

## 📖 Overview

**Trust-No-Client** is a deliberately vulnerable web application built with Python (Flask) and plain JavaScript. It features a simple "Clicker Game" where users are challenged to click a button 100 times within 10 seconds.

However, beneath the surface, the application violates the golden rule of web security: **"Never trust user input."** The game's logic and win states are entirely handled on the client side without any server-side validation, making it trivially easy to exploit.

This lab is designed for cybersecurity education, specifically to help students and security enthusiasts understand:

- Client-Side Validation bypass.
    
- In-memory Variable Manipulation.
    
- API Abuse using JavaScript Bookmarklets.
    

## 🚀 Quick Start (macOS / Linux)

You can easily spin up this lab locally using a Python Virtual Environment.

Bash

```
# 1. Clone the repository
git clone https://github.com/yourusername/Trust-No-Client.git
cd Trust-No-Client

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install flask

# 4. Run the vulnerable server (Runs on Port 8000 by default)
python app.py
```

_Navigate to `http://localhost:8000` in your browser to access the lab._

## 🎯 The Challenge

Try to win the game legitimately. You will quickly find that clicking 100 times in 10 seconds is nearly impossible. Your goal is to bypass the game's restrictions and trick the server into giving you the hidden flag.

## 🛠️ The Exploit (Spoiler Alert)

Because the game relies entirely on client-side JavaScript to track the score and trigger the win condition, attackers can manipulate the variables or call the API directly.

You can exploit this by creating a **Bookmarklet**. Create a new bookmark in your browser and paste the following JavaScript payload into the URL field:

JavaScript

```
javascript:(function(){ score = 100; checkWin(); })();
```

While on the game page, simply click the bookmarklet. You will instantly bypass the game logic and receive the success flag from the server.

## ⚠️ Disclaimer

This repository contains intentionally vulnerable code. It is created solely for educational purposes and authorized penetration testing training. Do not host this application on a public-facing server without proper isolation.
