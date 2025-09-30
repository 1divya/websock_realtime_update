# =========================
# README.md
# =========================
# FastAPI Active Users Realtime Demo

# Overview
# This project shows how to track the number of active users in an application in real time.
# When a user opens the app (and connects via WebSocket), the counter increases.
# When the user closes the connection, the counter decreases.
# All connected clients see the updated count instantly.

# Run locally
# 1. Install requirements: `pip install -r requirements.txt`
# 2. Run app: `uvicorn app.main:app --reload --port 8000`
# 3. Open http://localhost:8000/static/client.html in multiple browser tabs to see the count update.

# Notes
# - For production: Use a distributed data store (Redis) to keep track of connections across multiple servers.
# - Add authentication to track active *authenticated users*, not just connections.