import os

ENTRY = """Velvet Espresso with a Toasted-Rice Finish — 1 pot, 3-4 hours

750ml water; 18g cracked coffee beans; 1 vanilla pod (3g) split and scraped or 2 tsp extract; 12g dark brown sugar; 6g cocoa; 4g jasmine rice; 2 cracked cardamom pods; 6g orange peel, no pith; 1g salt.

Dry-toast rice and cardamom 90 seconds, nutty not brown. Add water, coffee, sugar, cocoa, peel, salt; simmer uncovered 85-90C, never boiling, 20 minutes. Off heat stir in vanilla (extract only now), rest 10 minutes. Lowest heat; top up 100ml hot water hourly.

Balance gate: sniff at 30cm — vanilla first, coffee second, cocoa last. If coffee bites, add 100ml water and 2g sugar; if flat, crack 6 more beans in.

Scent: vanilla custard over espresso, toasted-rice warmth, faint orange. For the room only, never on skin."""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    with open("./entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"\n[{len(ENTRY)} chars]")

if __name__ == "__main__":
    main()
