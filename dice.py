import random
dice = ['⚀', '⚁', '⚂', '⚃', '⚄', '⚅']
previous = None  # starting null

while True:
    input("Enter to roll...")
    current = random.randint(1,6)  #new num
    
    print(f"current: {dice[current-1]} {(current)}")
    if previous == None:
        print("first roll!,Enter again to compare.\n")
    else:
        print(f"previous : {dice[previous - 1]} {(previous)}")
        
        if current > previous:
            print("🎉 Higher!\n")
        elif current < previous:
            print("😔 Lower!\n")
        else:
            print("🤝 Draw!\n")
    previous = current  # current ab previous ban gaya agli roll ke liye

            



