"""Q9. Perform the following Set and Tuple operations: (2 Marks)
• Create a set of 5 programming languages (include 2 duplicates) — print to show uniqueness
• Create another set of 3 languages and perform: union, intersection, difference
• Create a tuple of 5 city names
• Count occurrences of a city, find its index, and check if a city exists in the tuple
• Try to modify the tuple and handle the error with a proper message
"""

Prgm_lang = {"Python","Java","C++","C","Javascript","Java","C++"}
print(Prgm_lang)
Languages = {"C","Javascript","php","HTML"}
Languages.union(Prgm_lang)
print(Languages)
Languages.intersection(Prgm_lang)
print(Languages)
Languages.difference(Prgm_lang)
print(Languages)