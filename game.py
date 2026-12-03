import pandas as pd

# Load the two Excel sheets as DataFrames.
animals = pd.read_excel("SmartQuestioning_KnowledgeBase.xlsx", sheet_name="Animals")
objects = pd.read_excel("SmartQuestioning_KnowledgeBase.xlsx", sheet_name="Objects")

# Choose a category.
while True:
    category = input("Think of an animal or object. Type animals or objects: ").strip().lower()
    if category == "animals":
        candidates = animals
        break
    elif category == "objects":
        candidates = objects
        break
    else:
        print("Wrong answer! Please type animals or objects.\n")

# The first two columns are ID and Name. The rest are features.
features = list(candidates.columns[2:])

while features:
    feature = features.pop(0)

    # Ignore blank and UNKNOWN values when building question options.
    known = candidates[feature].dropna()
    known = known[known.astype(str).str.upper() != "UNKNOWN"]
    choices = list(known.unique())

    # Do not ask questions that cannot separate the remaining candidates.
    if len(choices) < 2:
        continue

    if all(str(choice) in ("True", "False") for choice in choices):
        # Boolean feature: ask yes or no.
        answer = input(f"{feature}? (y/n): ").strip().lower()
        while answer not in ("y", "n"):
            answer = input("Please type y or n: ").strip().lower()
        expected = answer == "y"
    else:
        # Text or numeric feature: show the possible values.
        print(f"\n{feature}:")
        for number, choice in enumerate(choices, start=1):
            print(f"{number}. {choice}")

        answer = input("Choose a number: ").strip()
        while not answer.isdigit() or not 1 <= int(answer) <= len(choices):
            answer = input("Please choose one of the numbers: ").strip()
        expected = choices[int(answer) - 1]

    # UNKNOWN does not mean False: keep rows where this feature is unknown.
    unknown = candidates[feature].isna() | (
        candidates[feature].astype(str).str.upper() == "UNKNOWN"
    )
    candidates = candidates[(candidates[feature] == expected) | unknown]
    remaining = len(candidates)

    if remaining == 0:
        print("Sorry, I couldn't find a matching answer!")
        break
    elif remaining == 1:
        print("My guess is:", candidates.iloc[0]["Name"])
        confirmation = input("Is my guess correct? (y/n): ").strip().lower()
        while confirmation not in ("y", "n"):
            confirmation = input("Please type y or n: ").strip().lower()
        if confirmation == "y":
            print("Congratulations! I guessed correctly!")
        else:
            print("Sorry, my guess was wrong!")
            input("What was your correct answer? ")
        break

# Some items can remain indistinguishable after all available questions.
if len(candidates) > 1:
    print("I couldn't narrow it down to one answer.")
    print("Remaining possibilities:", ", ".join(candidates["Name"].astype(str)))
