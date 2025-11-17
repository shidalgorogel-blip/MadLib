class WordBank:
    def __init__(self, Noun, Verb, Adjective, place, emotion, animal, elebrity, object):
        self.words = set([Noun, Verb, Adjective, place, emotion, animal, elebrity, object])
        self.Noun = Noun
        self.Verb = Verb
        self.Adjective = Adjective
        self.place = place
        self.emotion = emotion
        self.animal = animal
        self.elebrity = elebrity
        self.object = object
        
    def display_words(self):
        for word in self.words:
            print(word)

Noun = input("Enter a noun: ")
Verb = input("Enter a verb: ")
Adjective = input("Enter an adjective: ")
place = input("Enter a place: ")
emotion = input("Enter an emotion: ")
animal = input("Enter an animal: ")
elebrity = input("Enter a famous celebrity: ")
object = input("Enter an object: ")

story = f'I was on my way to the {place} when I saw a {Adjective} {animal} {Verb}ing with a famous celebrity, {elebrity}. It made me feel so {emotion} that I dropped my {object} and picked up a random {Noun} instead!'

print(story)

with open("FaceProject/madlib_story.txt", "w") as file:
    file.write(story)

print("Your madlib story has been saved to FaceProject/madlib_story.txt")