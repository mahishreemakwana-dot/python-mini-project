
Q={"""Q If you throw a red stone into the blue sea, what will it become?
  A : wet    B: yellow  C: green   D: dry
 """ : "A",
   """Q: Which month has 28 days?
    A : all months   B: february   C : march  D : december
   """ : "A",
   """Q: If two’s company and three’s a crowd, what are four and five?
    A : 4   B: 5   C: 9   D:10""" : "C",
   """Q: What can travel around the world while staying in the same corner?
    A: The Moon   B: A Stamp   C: A Shadow   D: The Internet 
""" : "B"
   
}

levels=[100, 200, 300, 400]
for (que, ans),k in zip(Q.items(),levels):
    input(f"press enter to view question {k} rupees")
    y=input(f"{que}\n enter your answer:")
    if y.upper()==ans:
        print("sahi jawab")
    else:
        print("galat jawab!\n the game ends")
        break
else:
    print("congratulations you won the game!")

    
