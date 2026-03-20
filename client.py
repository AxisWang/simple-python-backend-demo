"""
Client example for the Simple Backend Server
"""

import requests
import json
import time

SERVER_URL = "http://127.0.0.1:8000"

def test_connection():
    """Test connection to the server"""
    try:
        response = requests.get(f"{SERVER_URL}/")
        if response.status_code == 200:
            print("✅ Connection successful!")
            print(f"Server message: {response.json()['message']}")
            return True
        else:
            print(f"❌ Connection failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure the server is running.")
        return False

def register_user(username, email, password):
    """Register a new user"""
    data = {
        "username": username,
        "email": email,
        "password": password
    }
    
    try:
        response = requests.post(f"{SERVER_URL}/register", json=data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ User '{username}' registered successfully")
            print(f"   Email: {result['user']['email']}")
            print(f"   Total users: {result['total_users']}")
            return result
        else:
            print(f"❌ Registration failed: {response.status_code}")
            print(f"   Error: {response.json().get('detail', 'Unknown error')}")
            return None
    except Exception as e:
        print(f"❌ Error during registration: {e}")
        return None

def login_user(username, password):
    """Login a user"""
    data = {
        "username": username,
        "password": password
    }
    
    try:
        response = requests.post(f"{SERVER_URL}/login", json=data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ User '{username}' logged in successfully")
            print(f"   Token: {result['token']}")
            return result
        else:
            print(f"❌ Login failed: {response.status_code}")
            print(f"   Error: {response.json().get('detail', 'Unknown error')}")
            return None
    except Exception as e:
        print(f"❌ Error during login: {e}")
        return None

def send_message(sender, receiver, text):
    """Send a message"""
    data = {
        "sender": sender,
        "receiver": receiver,
        "text": text
    }
    
    try:
        response = requests.post(f"{SERVER_URL}/message", json=data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Message sent successfully")
            print(f"   From: {sender} → To: {receiver}")
            print(f"   Text: {text[:30]}..." if len(text) > 30 else f"   Text: {text}")
            print(f"   Total messages: {result['total_messages']}")
            return result
        else:
            print(f"❌ Message sending failed: {response.status_code}")
            print(f"   Error: {response.json().get('detail', 'Unknown error')}")
            return None
    except Exception as e:
        print(f"❌ Error sending message: {e}")
        return None

def calculate(operation, values):
    """Perform calculation"""
    data = {
        "operation": operation,
        "values": values
    }
    
    try:
        response = requests.post(f"{SERVER_URL}/calculate", json=data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Calculation successful")
            print(f"   Operation: {operation}")
            print(f"   Values: {values}")
            print(f"   Result: {result['result']}")
            return result
        else:
            print(f"❌ Calculation failed: {response.status_code}")
            print(f"   Error: {response.json().get('detail', 'Unknown error')}")
            return None
    except Exception as e:
        print(f"❌ Error during calculation: {e}")
        return None

def get_stats():
    """Get server statistics"""
    try:
        response = requests.get(f"{SERVER_URL}/stats")
        if response.status_code == 200:
            result = response.json()
            print("📊 Server Statistics:")
            print(f"   Total users: {result['total_users']}")
            print(f"   Total messages: {result['total_messages']}")
            print(f"   Server status: {result['server_status']}")
            return result
        else:
            print(f"❌ Failed to get stats: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Error getting stats: {e}")
        return None

def run_demo():
    """Run a complete demo of all endpoints"""
    print("=" * 60)
    print("Simple Backend Server - Client Demo")
    print("=" * 60)
    print()
    
    # Test connection
    if not test_connection():
        print("Exiting demo. Please start the server first.")
        return
    
    print("\n" + "-" * 60)
    print("1. User Registration")
    print("-" * 60)
    
    # Register users
    user1 = register_user("alice", "alice@example.com", "password123")
    time.sleep(0.5)
    user2 = register_user("bob", "bob@example.com", "securepass")
    
    print("\n" + "-" * 60)
    print("2. User Login")
    print("-" * 60)
    
    # Login users
    login_result = login_user("alice", "password123")
    
    print("\n" + "-" * 60)
    print("3. Sending Messages")
    print("-" * 60)
    
    # Send messages
    send_message("alice", "bob", "Hello Bob! How are you doing today?")
    time.sleep(0.5)
    send_message("bob", "alice", "Hi Alice! I'm good, thanks for asking!")
    
    print("\n" + "-" * 60)
    print("4. Calculations")
    print("-" * 60)
    
    # Perform calculations
    calculate("add", [1, 2, 3, 4, 5])
    time.sleep(0.5)
    calculate("multiply", [2, 3, 4])
    time.sleep(0.5)
    calculate("subtract", [100, 20, 5])
    time.sleep(0.5)
    calculate("divide", [100, 2, 5])
    
    print("\n" + "-" * 60)
    print("5. Server Statistics")
    print("-" * 60)
    
    # Get stats
    get_stats()
    
    print("\n" + "=" * 60)
    print("Demo completed successfully!")
    print("=" * 60)

if __name__ == "__main__":
    # Run the demo
    run_demo()