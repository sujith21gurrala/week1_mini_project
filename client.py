import requests

BASE_URL = "http://127.0.0.1:5000"

# Get Categories
categories = requests.get(f"{BASE_URL}/categories")

# Get Notes
notes = requests.get(f"{BASE_URL}/notes")

print("========== NOTES REPORT ==========")

print("\nCATEGORIES:")
for category in categories.json():
    print(category["id"], category["name"])

print("\nNOTES:")
for note in notes.json():
    print("Title:", note["title"])
    print("Content:", note["content"])
    print("Category ID:", note["category_id"])
    print("-----------------------")

print("\nTotal Notes:", len(notes.json()))