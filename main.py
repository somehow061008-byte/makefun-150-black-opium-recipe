"""Make.fun entry: Kitchen Perfumery — An Inspired-By Black Opium Recipe.

Prints the confirmed entry text: a 30g, 20%-strength kitchen perfumery
recipe for an espresso-vanilla EDP inspired by Black Opium, with weighed
ingredients, blending steps, maceration time, and safety notes.
"""

ENTRY = """Midnight Espresso EDP (30g batch, 20% strength)
Weigh on a 0.01g scale into a clean 50ml amber glass bottle: perfumer's alcohol (190-proof) 24.0g; vanilla accord 2.0g; black coffee accord 1.0g; jasmine (10% dilution) 0.8g; pear accord 0.8g; orange blossom (neroli) accord 0.6g; cedarwood EO 0.4g; patchouli EO 0.2g; pink pepper EO 0.2g.
Steps: 1) Add all fragrance oils/accords first and swirl gently for 60 seconds. 2) Pour in the alcohol, cap tightly, and invert slowly 20 times. 3) Cure/macerate in a cool, dark cupboard for 2-4 weeks, swirling every few days, then funnel into a 30ml atomizer.
Safety: Use IFRA-compliant skin-safe oils only. Patch-test 1 drop on your inner forearm and wait 24 hours for irritation before regular wear. Avoid eyes and broken skin."""


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
