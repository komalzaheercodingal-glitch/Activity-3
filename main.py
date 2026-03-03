# Write a program to create a List with five students' details (roll no, name, grade). Then convert that list into a dictionary.

students = [[3, "Komal Zaheer ", 7], [4, "Emma", 9], [5, "Victor", 12]]
def test(lst):
	result = {}
	for item in lst:
		result[item[0]] = item[1:]
	return result
print("\nOriginal list of lists:")
print(students)
print("\nConverted  lists to a dictionary:")
print(test(students))