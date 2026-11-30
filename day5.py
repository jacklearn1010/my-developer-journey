
##------------LISTS------------##
## Lists are mutable, ordered collections of elements.

tasks = ["Learn Python", "Practice SQL"]

tasks.append("Practice Git")
tasks.insert(1, "Read Documentation")
tasks.remove("Practice SQL")

print(tasks)
print("Total tasks:", len(tasks))

technologies = ["Python", "SQL", "Git", "Docker", "Kubernetes"]
technologies.append("Learn Docker")
technologies.remove("Docker")
print(technologies)
print("Total technologies:", len(technologies))


##------------TUPLES------------##

##----------IMMUTABLE ELEMENTS----------##
##----------elements cannot be changed once created----------##

coordinates = (10.0, 20.0)

print(coordinates)
print("Total coordinates:", len(coordinates))


##-------------SETS------------##

##----UNIQUE ELEMENTS----##

skills = {"Python", "SQL", "Git", "Docker", "Kubernetes"}
print(skills)
print("Total skills:", len(skills))

emails = [
    "john@example.com", 
    "jane@example.com", 
    "bob@example.com",
    "alice@example.com",
    "john@example.com"
    ]

unique_emails = set(emails)
print(unique_emails)
print("Total unique emails:", len(unique_emails))

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)  # Union
print(a & b)  # Intersection
print(a - b)  # Difference

##------------DICTIONARIES------------##

person = {
    "name": "John Doe",
    "age": 30,
    "city": "New York"
}


print(person)
print("Name:", person["name"])
print("Age:", person["age"])
print("City:", person["city"])

print(person.get("name"))
print(person.get("age"))
print(person.get("city"))
print(person.get("country", "Not Found"))


##--------------Nested Dictionaries--------------##

user = {
    "user1": {
        "name": "John Doe",
        "age": 30,
        "address": {
            "street": "123 Main St",
            "city": "New York",
        "zip": "10001"
        }
    },
    "user2": {
        "name": "Jane Smith",
        "age": 25,
        "address": {
            "street": "456 Elm St",
            "city": "Los Angeles",
            "zip": "90001"
        }
    }

}

print(user["user1"]["name"])
print(user["user2"]["address"]["city"])

developer = {
    "name": "Alice Johnson",
    "age": 28,
    "learning_stage": "Intermediate",
    "technologies": ["Python", "SQL", "Git", "Docker"],
    "roadmap": {
        "day5": "Learn Python dictionaries and nested dictionaries",
    }
}
print(developer["name"])
developer["learning_stage"] = "beginner"
developer["project"] = ["Python Developer"]

for key, value in developer.items():
    print(key, ":", value)