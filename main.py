import os

LINES = [
    "Midnight Vanilla Coffee, inspired by Black Opium's public notes, about 30g.",
    "A beginner inspired-by blend, not the proprietary formula.",
    "Weigh perfumer's alcohol 24.0g into a clean glass bottle; set aside.",
    "Weigh vanilla oleoresin 1.8g and black coffee absolute 0.9g.",
    "Weigh jasmine absolute 0.9g and orange blossom absolute 0.6g.",
    "Weigh pear fragrance oil 0.6g and pink pepper oil 0.3g.",
    "Weigh patchouli oil 0.6g and cedarwood oil 0.3g.",
    "Stir vanilla, coffee, patchouli and cedar until dissolved.",
    "Stir in jasmine, orange blossom, pear and pink pepper.",
    "Add the alcohol slowly, seal, and shake one minute.",
    "Label and macerate in a cool dark cupboard for 3-4 weeks.",
    "Shake daily in week one, then leave undisturbed to cure.",
    "If cloudy, coffee-filter it and cure one more week.",
    "Patch test one drop on the inner elbow; wait 24 hours.",
    "Stop if itching or redness; keep from flame, eyes, broken skin.",
    "Never exceed a supplier's skin-use maximum.",
]


def main():
    text = "\n".join(LINES) + "\n"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
