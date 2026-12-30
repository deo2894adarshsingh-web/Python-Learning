info  = {
    "name" : "adarsh kumar singh",
    "learing" : "coding",
    "age" : 18,
    "marks" : 98.3,
    "list" : [1,2,3,4,5,6]
}
print(info)
#dictionary
student = {
    "name" : "adarsh kumar singh",
    "subject" : {
        "physics" : 65,
        "chemistry" : 87,
        "mathematics" : 98

    }
}
print(student["name"])
print(student)
print(list(student.values()))
print(list(student.items()))
pairs = list(student.items())
print(pairs[1])
print(student.get("name"))
student.update({"city" : "delhi"})    
print(student)
#nested dictionary
