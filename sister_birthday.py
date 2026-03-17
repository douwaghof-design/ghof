import time
import random

# Fun prank ideas for a birthday
pranks = [
    "Surprise her with a confetti explosion! 🎉",
    "Set the alarm clock to go off at midnight! ⏰",
    "Send her a fake invitation to her own surprise party! 🎊",
    "Hide her birthday cake in the oven! 🎂",
]

# Function to execute pranks
def execute_prank(prank):
    print(f\"[Prank Alert!] {prank}\")
    time.sleep(3)  # Simulating the prank execution time

print("It's time for some birthday fun!")
random.shuffle(pranks)

# Execute a random series of pranks
for prank in pranks:
    execute_prank(prank)

# Finally wishing her a happy birthday
print("Happy Birthday to the best sister! 🎈🎂 May your day be filled with joy and laughter!")