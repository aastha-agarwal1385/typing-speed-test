import time
import random

sentences=["The quick brown fox jumps over the lazy dog near the river bank.",

"Typing fast requires accuracy, focus, and consistent daily practice.",

"She bought fresh vegetables from the market early in the morning.",

"Technology is evolving rapidly, changing how we learn and work.",

"The gentle breeze made the evening walk feel calm and refreshing.",

"Reading books regularly improves vocabulary and sharpens the mind.",

"He forgot his umbrella and got drenched in the sudden rain.",

"A cup of hot tea can make any stressful day feel better.",

"The bright stars filled the night sky with silent beauty.",

"Practice makes progress, even when perfection seems far away.",

"The small kitten slept peacefully beside the warm fireplace.",

"Learning new skills opens doors to unexpected opportunities.",

"She organized her desk to create a clean and productive workspace.",

"The train arrived late, but the journey was comfortable and smooth.",

"Healthy habits build a strong foundation for a balanced life.",

"The aroma of freshly baked bread spread throughout the house.",

"He solved the puzzle after hours of careful thinking and patience.",

"Music has the power to heal emotions and lift the spirit.",

"The colorful flowers bloomed beautifully in the spring sunshine.",

"Staying curious helps the mind remain active and creative."]

test_sentence=random.choice(sentences)
print("you have to type the following sentence:")
print(test_sentence)
print("press enter whenever you are ready.")
start_time=time.time()
user_input=input("start typing:")
end_time=time.time()
time_taken=end_time-start_time
count=len(test_sentence.split(" "))
print(f"time taken to print the sentence: {time_taken} seconds")
print(f"you typed total: {count} words")
print(f"your typing speed: {(count) / (time_taken / 60 ):.2f} wpm")
