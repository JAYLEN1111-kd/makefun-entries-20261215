import os

ENTRY = """Kitchen Perfumery: a sweet iris-gourmand inspired by La Vie Est Belle (public notes only, original blend).
Weigh in grams: perfumer's alcohol 18.0; blackcurrant bud absolute 0.15; pear ester blend 0.25; iris butter 0.4; jasmine absolute 0.3; orange blossom absolute 0.2; praline accord 0.5; vanilla absolute 0.6; patchouli oil 0.25; tonka bean absolute 0.35.
Mix (~21 g total): stir absolutes into the alcohol in a glass vial, add oils last, swirl gently. Cap, store dark, shake daily; macerate 3-4 weeks. Chill overnight, filter through a coffee filter into a spray bottle, rest 3 days.
Safety: patch-test on the inner elbow for 24 hours; skip it if skin turns red or itchy."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(ENTRY)
print(ENTRY)
