contacts = {
    "number": "4",
    "students": 
        [
            {"name":"sarah", "email":"sara@example.com"},
            {"name": "amit", "email":"amit@example.com"},
            {"name": "jack", "email":"jack@example.com"},
            {"name": "rock", "email":"rock@example.com"}
        ]
}

for student in contacts["students"]:
    print(student["email"])