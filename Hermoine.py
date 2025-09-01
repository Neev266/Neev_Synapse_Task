letter_bag = input("Enter the string: ").lower() # Convert everything to lowercase for ease later on

word_req=['l','u','m','o','s']
last_step=-1

for letter in word_req:
    if letter in letter_bag:
        last_step=max(last_step, letter_bag.find(letter)) 
        # Find method is return the first location the letter is encoutered
    else:
        print("Hermione cannot form the word LUMOS")
        print(-1)
        exit()

print(f"The last step where Hermione will find the word lumos is: {last_step+1}") # Since it has zero based indexing we add one