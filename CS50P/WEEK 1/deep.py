ques = input("what is the answer to the Great Question of Life, the Universe and Everything? ")
q = ques.lower().strip()
if q == "42" or q == "forty two" or q == "forty-two":
    print("yes")
else:
    print("No")
