import requests
import time

BASE_URL = "http://localhost:8000"

def wait_for_api():
    for _ in range(10):
        try:
            response = requests.get(f"{BASE_URL}/")
            if response.status_code == 200:
                print("API is ready.")
                return
        except requests.ConnectionError:
            print("Waiting for API...")
            time.sleep(1)
    raise Exception("API failed to start.")

def test_crud():
    try:
        # 1. Create Task
        print("1. Creating Task...")
        task_data = {"title": "Test Task", "description": "This is a test task.", "completed": False}
        response = requests.post(f"{BASE_URL}/tasks/", json=task_data)
        if response.status_code != 201:
            print(f"Create failed: {response.status_code} - {response.text}")
            exit(1)
        task = response.json()
        task_id = task["_id"]
        print(f"Created task: {task_id}")

        # 2. Get Task
        print("2. Getting Task...")
        response = requests.get(f"{BASE_URL}/tasks/{task_id}")
        if response.status_code != 200:
            print(f"Get failed: {response.status_code} - {response.text}")
            exit(1)
        if response.json()["title"] != "Test Task":
            print(f"Title mismatch: {response.json()}")
            exit(1)
        print("Retrieved task.")

        # 3. Update Task
        print("3. Updating Task...")
        update_data = {"completed": True}
        response = requests.put(f"{BASE_URL}/tasks/{task_id}", json=update_data)
        if response.status_code != 200:
            print(f"Update failed: {response.status_code} - {response.text}")
            exit(1)
        if response.json()["completed"] != True:
            print(f"Update verification failed: {response.json()}")
            exit(1)
        print("Updated task.")

        # 4. List Tasks
        print("4. Listing Tasks...")
        response = requests.get(f"{BASE_URL}/tasks/")
        if response.status_code != 200:
            print(f"List failed: {response.status_code} - {response.text}")
            exit(1)
        if len(response.json()) == 0:
            print("List returned empty.")
            exit(1)
        print("Listed tasks.")

        # 5. Delete Task
        print("5. Deleting Task...")
        response = requests.delete(f"{BASE_URL}/tasks/{task_id}")
        if response.status_code != 204:
            print(f"Delete failed: {response.status_code} - {response.text}")
            exit(1)
        print("Deleted task.")

        # 6. Verify Deletion
        print("6. Verifying Deletion...")
        response = requests.get(f"{BASE_URL}/tasks/{task_id}")
        if response.status_code != 404:
            print(f"Deletion verification failed: {response.status_code} - {response.text}")
            exit(1)
        print("Verified deletion.")

    except Exception as e:
        print(f"Exception during test: {e}")
        exit(1)

if __name__ == "__main__":
    wait_for_api()
    test_crud()
    print("All tests passed!")
