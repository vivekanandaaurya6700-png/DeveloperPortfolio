
import urllib.request
import json

url = "https://jsonplaceholder.typicode.com/users/1"

response = urllib.request.urlopen(url)

data = json.loads(response.read().decode())

print("API RESPONSE")
print("============")
print(json.dumps(data, indent=4))

with open("response.json", "w") as file:
    json.dump(data, file, indent=4)

print("\nAPI data saved successfully!")
