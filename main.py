import os

JOKE = 'Sorry I\'m late — my GPS said "recalculating" so often I assumed it was having a crisis and pulled over to hold its hand.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
