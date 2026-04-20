from fastapi.testclient import TestClient
from app.main import app
import traceback

client = TestClient(app)

def run_tests():
    try:
        print("Testing /auth/register...")
        res = client.post("/auth/register", json={
            "name": "Test Owner",
            "email": "testowner@example.com",
            "password": "password123",
            "role": "owner"
        })
        print(f"Register status: {res.status_code}")
        if res.status_code not in [200, 201, 400]:
            print(res.text)
    except Exception as e:
        traceback.print_exc()

if __name__ == "__main__":
    run_tests()
