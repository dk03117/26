
fruits = [] 

# 1. APPEND
fruits.append("apple")
fruits.append("banana")
fruits.append("cherry")
print("After append:", fruits)

# 2. REMOVE 
fruits.remove("banana") 
print("After remove banana:", fruits)

# 3. MODIFY
fruits[0] = "mango"  
print("After modify first fruit:", fruits)

# 4. POP 
last_fruit = fruits.pop()
print("Popped fruit:", last_fruit)
print("After pop:", fruits)
