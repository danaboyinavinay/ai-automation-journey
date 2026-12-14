# 1.Lists - Lists are ordered collections of items that can be of any data type. They are mutable, meaning you can change their content without changing their identity. Lists are defined using square brackets [].

# Example 1:

# fav_programming_language=["Python","C","C++","Java","Kotlin"]
# fav_programming_language.append("C#")
# print(fav_programming_language)
# fav_programming_language.remove("C#")
# print(fav_programming_language)

# Example 2:
# numbers=[1,5,3,6,2,7,4,9,8,10]
# minimum=min(numbers)
# maximum=max(numbers)
# print(f"The largest number is: {maximum}")
# print(f"The smallest number is: {minimum}")

#  2.Tuples- A tuple is similar to a list, but it cannot be modified after creation.

# Example 1:
# days=("Sunday","Monday","tuesday","Wednesday","Thursday","Friday","Saturday")
# print(days[0]) # prints the first day in days
# print(days[-1]) # prints the last day in days 

# 3.Dictionaries - A dictionary store information in Key-Value pairs.

# Example 1:
# student={
#     "name":"Rahul",
#     "age":22,
#     "city":"Hyderabad",
#     "Course":"B-Tech"
# }
# print(student["name"])
# print(student["age"])
# student["skills"]=["Python","Java","SQL"]
# student["age"]=23
# print(student.keys())
# print(student.values())
# print(student.items())
# print(student.get("name"))
# print(student)

# for key,value in student.items():
#     print(f"{key}:{value}")


# 4.Sets - A set store unique values and automatically removes duplicates. Sets are unordered and do not support indexing.

# Example 1:
# numbers={1,2,3,4,5,6,7,8,9,10}
# numbers.add(11) # add() is used to insert new element into set
# numbers.remove(5) # remove() is used to delete existing element from set
# print(numbers)

# Example 2: Set operations

# a={1,6,3,4}
# b={6,8,9,2}
# print(a.union(b))
# print(a.intersection(b))
# print(a.difference(b))

# Example 3: Removing duplicates from list by converting it into set 
# numbers=[1,5,3,5,1,7,9,4]
# numbers=set(numbers)
# print(numbers)

