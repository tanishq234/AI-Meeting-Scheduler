import requests

BASE_URL = "http://127.0.0.1:8000"

def main():
    print("--- Creating Users ---")
    users = [
        {"name": "Alice", "email": "alice@example.com"},
        {"name": "Bob", "email": "bob@example.com"},
        {"name": "Charlie", "email": "charlie@example.com"},
    ]
    for user in users:
        try:
            requests.post(f"{BASE_URL}/users/", json=user)
        except requests.exceptions.RequestException as e:
            print(f"Could not create user {user['name']}. Is the backend running? Error: {e}")
            return
    print("Users created successfully.")

    print("\n--- Posting Initial Chat Messages ---")
    messages = [
        {"user_id": 1, "content": "Hi team, let's set up a planning meeting for next week."},
        {"user_id": 2, "content": "Sounds good. I can do Tuesday at 3 PM."},
        {"user_id": 3, "content": "Tuesday at 3 PM works for me as well."},
        {"user_id": 1, "content": "Perfect, Tuesday at 3 PM is confirmed for me too."},
    ]
    for msg in messages:
        requests.post(f"{BASE_URL}/messages/?user_id={msg['user_id']}", json={"content": msg['content']})
    print("Initial chat messages posted.")

if __name__ == "__main__":
    main()