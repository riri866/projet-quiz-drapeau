import random


flags = {
    "France": "🇫🇷",
    "Germany": "🇩🇪",
    "Japan": "🇯🇵",
    "Brazil": "🇧🇷",
    "Canada": "🇨🇦",
    "Italy": "🇮🇹",
    "India": "🇮🇳",
    "United States": "🇺🇸",
    "South Korea": "🇰🇷",
    "Australia": "🇦🇺"
}

def quiz_drapeaux():
    score = 0
    countries = list(flags.keys())
    random.shuffle(countries)
    for country in countries:
        user_input = input(f"What is the flag of qu'elle est le drapeau de la {country}? ")
        if user_input.strip() == flags[country]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct flag is {flags[country]}")
    print(f"Your final score is: {score}/{len(flags)}")

if __name__ == "__main__":
    quiz_drapeaux()