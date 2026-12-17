import os

ENTRY = """Velvet Espresso, Simmered Not Sprayed
Need: coffee beans 30 g, ground coffee 10 g, 1 split vanilla pod 3 g, vanilla extract 5 g, cocoa 4 g, dark brown sugar 12 g, cinnamon stick 4 g, orange peel 8 g, cloves 1 g, water 750 g.
1. Toast beans in a dry pan 3 minutes until glossy; crush half with a mug base.
2. Put all but the vanilla extract in a small pot; pour over the water.
3. Simmer, never boil, 20 minutes, lid ajar; stir at minute 10.
4. Off heat, stir in vanilla extract, rest 5 minutes, set the warm pot in the room.
Scent: espresso first, then vanilla cream and caramel, cocoa-cinnamon underneath, orange at the edge — a quiet hotel lobby, not a cafe queue. Top up 250 g water, re-simmer once tomorrow. Room scent only: do not drink or put on skin."""


MIN_CHARS = 740
MAX_CHARS = 800


def main():
    # Structured-recipe gate: title, Need in grams, numbered steps,
    # scent description, room-only safety close.
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert ENTRY.startswith("Velvet Espresso")
    assert "\nNeed: " in ENTRY and "30 g" in ENTRY and "750 g" in ENTRY
    for step in ("1. Toast", "2. Put", "3. Simmer", "4. Off heat"):
        assert step in ENTRY, step
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    # Brief guards: kitchen-only, no flammable solvent, no skin use.
    for banned in ("alcohol", "essential oil", "perfume oil", "spray on"):
        assert banned not in ENTRY.lower(), banned
    assert ENTRY.rstrip().endswith("put on skin.")
    with open(out, encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
