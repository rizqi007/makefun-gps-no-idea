import os

LINE = "No worries about missing that exit \u2014 I've found you a lovely scenic route home that only adds forty minutes and three of your favourite roundabouts."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
