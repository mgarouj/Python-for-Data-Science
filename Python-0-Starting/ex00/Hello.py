# Initialize data structures with initial values
ft_list = ["Hello"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}

# Modify list: append a new element
ft_list.append('World!')

# Modify tuple: create a new tuple with updated values
ft_tuple = ("Hello", "Morocco!")

# Modify set: remove an element and add a new one
ft_set.pop()
ft_set.add('Khouribga!')

# Modify dictionary: update the value associated with 'Hello' key
ft_dict['Hello'] = '1337Khouribga!'

# Display the final state of all data structures
print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)

# ============================================
# What I learned from this exercise:
# ============================================
# 1. Lists are mutable: I can use .append() to add elements
# 2. Tuples are immutable: I can't modify them, but I can reassign the variable
# 3. Sets are mutable and unordered: I can use .add() and .pop() to modify them
#    and they automatically remove duplicates ("Hello" appears only once)
# 4. Dictionaries are mutable: I can access and modify values using keys
# 5. Understanding these core data structures is fundamental for Python programming