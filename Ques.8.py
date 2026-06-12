"""Q8. Perform the following List operations: (2 Marks)
• Create a list of 5 student names
• Add 2 more names using append() and insert()
• Remove a name using remove() and delete by index using pop()
• Sort the list alphabetically and print it in reverse order
• Slice the list to print only the first 3 elements"""

Students_Name =["Rahul","Akshay","Arpit","Aakash","Siddharth"]
Students_Name.append("Prashant")
print(Students_Name)
Students_Name.insert(1 ,"Lucky")
print(Students_Name)

Students_Name.remove("Aakash")
print(Students_Name)

Students_Name.pop(2)
print(Students_Name)

print(Students_Name[::-1])

print(Students_Name[0][:3],Students_Name[1][:3],Students_Name[2][:3],Students_Name[3][:3],Students_Name[4][:3])
