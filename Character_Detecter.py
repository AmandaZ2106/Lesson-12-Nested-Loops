word=input("Please enter a string:")
character=input("Please enter a character in your string:")
i=0
count=0
while i<len(word):
    if (word[i]==character):
        count=count+1
    i=i+1
print("The number of times",character,"appears in your string is",count)        