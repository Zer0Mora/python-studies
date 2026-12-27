#slicing = create a substring by extracting elements from another string
#       indexing[] or slice()
#       [start:stop:step]

name = "Jhon Smith"

#   indexing[]

first_name = name[0:4]
last_name = name[5:]
funky_name = name[::2]
reversed_name = name[::-1]

print(first_name)
print(last_name)
print(funky_name)
print(reversed_name)

print("") #just for terminal display

#   slice()

website1 = "http://youtube.com"
website2 = "http://wikipedia.com"

slice = slice(7,-4)

print(website1[slice])
print(website2[slice])