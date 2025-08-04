with open("wiki.txt", "w") as f:
    f.write("Wikipedia is a free online encyclopedia written and maintained by a community of volunteers.")

with open("wiki.txt", "r") as f:
    print("Initial read:")
    print(f.read(5))  # Read first 5 characters

    f.seek(0)  # Move pointer back to the beginning
    print("\nMoving pointer to beginning and reading 11 letters:")
    print(f.read(11))  # Read 11 letters

    f.seek(25)  # Move pointer to index 25
    print("\n Reading 7 letters from index 25:")
    print(f.read(7))