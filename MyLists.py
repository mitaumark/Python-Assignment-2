#Created an empty list named my_list
my_list=[ ]
#Printing the empty list
print("Initial list:", my_list)
#Appending elements to the list
my_list.append(10,)
my_list.append(20)
my_list.append(30)
my_list.append(40)
#Printing the list after appending elements
print("List after Appending:", my_list)
#Inserting an element at the second position of the list
my_list.insert(1, 15)
#Printing the list after inserting an element
print("List after Inserting:", my_list)
#Extending the list with another list
my_list.extend([50, 60, 70])
#Printing the list after extending it
print("List after Extending:", my_list)
#Removing an element from the list
my_list.remove(70)
#Printing the list after removing an element
print("List after Removing:", my_list)
#Sorting the list in ascending order
my_list.sort()
#Printing the list after sorting
print("List after Sorting:", my_list)
#Finding and printing the index of element 30 in the list
index_of_30 = my_list.index(30)
print("Index of 30:", index_of_30)
