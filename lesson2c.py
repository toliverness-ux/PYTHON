# python dictionary
person={
    "firstname": "Metro",
    "lastname": "Boomin",
    "age": 27,
    "colors": ["blue", "green"],
    "salary": 10000
}
# show output
print(person)
# print age
print(person["age"])
# print salary 
print(person["salary"])
# add new key value
person["passport"] = "B0088Hn"
# show output
print(person)
# change age to 34
person["age"] =34
# show output
print(person)
# delete lastname
del person["lastname"]  
# show output
print(person)
