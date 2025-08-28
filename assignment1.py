# 1. How do you concatenate two strings in Python?
  
#Taking two string in variable
string1 = "nihalkumar"
string2 = "@gmail.com"
#concatenate in one variable
result = string1+string2
print(f"1. concatenated result is =",result)  #output- nihalkumar@gmail.com

# 2. What is the difference between the + operator and the join() method for concatenating strings?

# '+' operator is Simple and intuitive for joining a small number of strings.
string3 = "operation"
string4 = "marathon"
result = string3+" "+string4
print(f"2. '+' operator result = ",result) #output-operation marathon

# join() operator  is a string method used to concatenate iterable items (like a list or tuple of strings) into a single string
my_list = ["Hello", "World"]
separator = " " #separates the two string
result = separator.join(my_list) 
print(f"3. join operator result = ",result)# output-Hello World


# 3. How do you access individual characters in a string?
string = "python"
print(f"3. first character = ",string[0]) #print first character -p
print(f"   second character = ",string[5]) #print last character -n

# 4. What method is used to find the length of a string in Python?
string = "my name is Nihal"
print(f"4. length of the string = ",len(string)) #len function is used to find the length of string-16

# 5. How can you convert a string to uppercase in Python?
string = "python"
print(f"5. uppercase of python = ",string.upper()) #upper function converts string into uppercase-PYTHON

# 6. How can you convert a string to lowercase in Python?
string = "PYTHON"
print(f"6. lowercase of PYTHON = ",string.lower()) #lower function converts string into lowercase-python

# 7. What method is used to replace substrings within a string?
string = "Java is the best programming language"
print(f"7. replacing java by python = ",string.replace("Java","Python")) #output-Python is the best programming language

# 8. How can you split a string into a list of substrings based on a delimiter?
string = "apple,banana,pomegranate,grape"
fruits = string.split(",")
print(f"8. spliting string into list = ",fruits) # Output = ['apple', 'banana', 'cherry', 'grape']

# 9. How do you check if a string starts with a particular substring?
string = "VS code editor"
print("9. string starts with VS = ",string.startswith("VS"))    #output true
print("   string starts with code =",string.startswith("code"))  #output false
print("   string starts with editor =",string.startswith("editor"))#output false

# 10. How do you check if a string ends with a particular substring?
string = "VS code editor"
print(f"10. string ends with VS = ",string.endswith("VS"))    #output false
print(f"    string ends with code = ",string.endswith("code"))  #output false
print(f"    string ends with editor = ",string.endswith("editor"))#output true

# 11. How can you remove leading and trailing whitespace from a string?
string = " python "
print(f"11. output= ",string.strip()) #output "python"

# 12. What method is used to find the index of the first occurrence of a substring within a string?
string = "I am from Noida setor-16"
print(f"12. index of first occurrance of a substring = ",string.find("Noida")) #output index of first "Noida" is 10

# 13. How can you count the number of occurrences of a substring within a string?
string = "True False True False False True False"
print(f"13. Number of occurrances of a substring = ",string.count("False")) #output is 4 times False

# 14. How do you check if a string contains only alphabetic characters?
string = "nihal"
string2 = "nihal123@gmail.com"
print(f"14. find the given string having only alphabet = ",string.isalpha()) #output true
print(f"    find the given string having only alphabet = ",string2.isalpha()) #output false

# 15. How do you check if a string contains only numeric characters?
string = "123456789"
string2 = "nihal123@gmail.com"
print(f"15. find the given string having only numeric character = ",string.isdigit())   #output true
print(f"    find the given string having only numeric character = ",string2.isdigit())  #output false

# 16. How can you check if a string is a palindrome?
text= " malayalam"
reversed_text = text[::-1]
check_palindrome = text==reversed_text
print(check_palindrome) #output-true

# 17. How can you reverse a string in Python?
string = "Nihal"
reverse = string[::-1]
print(f"17. reverse of Nihal = ",reverse) #output-"lahin"

# 18. How do you format a string with placeholders for variable values?
name = "nihal"
roll = "123"
city = "delhi"
print("18. My name is {} and my roll code is {} and i am from {}".format(name,roll,city)) #output-my name is nihal and my roll code is 123 and i am from delhi

# 19. How do you access a substring of a string using slicing?
string = "Beginner"
substring = string[0:5:1]
print(f"19. Acessing substring from Beginner =  ",substring) #output="Begin"

# 20. How can you remove specific characters from a string in Python?
string = "beginner"
removed = string.replace("ner"," ")
print(f"20. Removing specific characters from beginner = ",removed) #output="begin"


      