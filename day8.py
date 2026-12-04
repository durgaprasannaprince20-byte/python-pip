import json

student = {
    "name": "Durga",
    "age": 25,
    "course": "Python"
}

result = json.dumps(student)

print(result)

import json

data = '{"name": "Durga", "age": 25}'

result = json.loads(data)

print(result["name"])