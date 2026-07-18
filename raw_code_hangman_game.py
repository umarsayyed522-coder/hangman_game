import random
f=open("words.txt","r")


words=f.read().splitlines()

word=random.choice(words)

f_l=word[0]
l_l=word[-1]

print(f"First Letter is : {f_l}")
print(f"Last Letter is : {l_l}\n")

print(f"Length of Word : {len(word)}\n")

attempt = 3
while(attempt>0):
    w=input("Enter the Reamining Middle Words :")
    final_word= f_l + w + l_l

    if(final_word==word):
        print("\nYOU GUESSED CORRECT ")
        print("YOU WIN !!!!!\n")
    else:
        attempt=attempt-1
        print("\nWRONG GUESSS......\n")
        print("TRY AGAIN #######")

    if(attempt==1):
        print("\nHINT........\n")
        print(f"\nSecond Letter of word is {word[1]}\n")
    
if (attempt==0):
    print("\nYOU LOSE......\n")
    print(f"The Correct word was {word}\n")


f.close()
