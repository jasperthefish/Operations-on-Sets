# Write a program to create a set and perform the mentioned operations on that set.
s = {1, 2, 44, "cat", "bird"}
print(s)

s.add("frog")
print(s)

s.pop()
print(s)

s.remove("frog")
print(s)


# intersection, union, difference
set1 = {"green", "blue"} 
set2 = {"blue", "yellow"}
print(set1.intersection(set2))
print(set1.union(set2))
print(set1.difference(set2))
print(set2.difference(set1))