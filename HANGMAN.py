import random
stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', r'''
  +---+
  |   |
      |
      |
      |
      |
=========''']

word_list=["python","java","anaconda","mouse "]

lives=6
chosen_word=random.choice(word_list)
print(chosen_word)
#create a placeholer variable with same number of blamk as chosen_word
placeholder=""
word_len=len(chosen_word)
for position in range(word_len):
    placeholder+="_"
print(placeholder)


game_over=False
correct_letter=[]
while not game_over :
    guess=input("enter a letter : ").lower()

    display=""

    for letter in chosen_word:
        if letter==guess:
            display+=letter
            correct_letter+=letter
        elif letter in correct_letter:
            display+=letter
            
        else:
            display+="_"
    print(display)
    if guess not in chosen_word:
        lives-=1
        if lives==0:
            game_over=True
            print("out of lives you lost")


    if "_" not in display:
        game_over=True
        print("your win")

print(stages[lives])



