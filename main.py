import os

LINES = [
    "Midnight Vanilla Coffee: inspired by Black Opium's public notes, about 30g.",
    "A beginner inspired-by blend, not the proprietary Black Opium formula.",
    "Weigh perfumer's alcohol 24.0g into a clean glass bottle and set aside.",
    "Weigh vanilla oleoresin 1.8g and black coffee absolute 0.9g.",
    "Weigh jasmine absolute 0.9g and orange blossom absolute 0.6g.",
    "Weigh pear fragrance oil 0.6g and pink pepper oil 0.3g.",
    "Weigh patchouli oil 0.6g and cedarwood oil 0.3g.",
    "In a small glass, stir vanilla, coffee, patchouli and cedar until dissolved.",
    "Stir in jasmine, orange blossom, pear and pink pepper.",
    "Pour the alcohol in slowly, seal, and shake for one minute.",
    "Label with the date; macerate in a cool dark cupboard 3-4 weeks.",
    "Shake daily in the first week, then leave it undisturbed to cure.",
    "If cloudy, filter through a coffee filter and cure one more week.",
    "Patch test: one drop on the inner elbow, wait 24 hours before wearing.",
    "Stop if itching or redness appears; keep from flame, eyes and broken skin.",
    "Never exceed any supplier's skin-use maximum for a material.",
]


def main():
    text = "\n".join(LINES) + "\n"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
