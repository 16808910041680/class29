class flashcards:
    def __init__ (self, word, meaning):
        self.word = word
        self.meaning = meaning
    def string (self):
        return self.word+": "+self.meaning
flash = []
print ("Flashcards")
while True:
    w = input("Enter a word (or 'q' to quit): ")
    if w == 'q':
        break
    else:
        meaning = input("Enter the word's meaning:")
        flash.append(flashcards(w, meaning))
print ("You entered the following flashcards:")
for card in flash:
    print (card.string())
