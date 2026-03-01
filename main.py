total=0
change=0
contraction_total=0

with open ("script.txt") as file:
	script=(file.read())
	script=script.replace("Bee", "\033[43mBee\033[0m").replace("Bees", "\033[43mBees\033[0m").replace("Bee's", "\033[43mBee's\033[0m").replace("bee", "\033[43mbee\033[0m").replace("bees", "\033[43mbees\033[0m").replace("bee's", "\033[43mbee's\033[0m")
	print (script)
	for line in script.split("\n"):
		if "Bee" in line or "Bees" in line or "Bee's" in line or "bee" in line or "bees" in line or "bee's" in line:
			total=total+1
		if "'" in line:
			contraction_total=contraction_total+1
	script=script.replace("Bee", "\033[43mMoth\033[0m").replace("Bees", "\033[43mMoths\033[0m").replace("Bee's", "\033[43mMoth's\033[0m").replace("bee", "\033[43mmoth\033[0m").replace("bees", "\033[43mmoths\033[0m").replace("bee's", "\033[43mmoth's\033[0m")

with open ("reversed.txt", "w") as outfile:
	for line in script.split("\n"):
		outfile.write(line[::-1] + "\n")

	print (script)
	print (f"Number of times 'Bee' is counted: " + str(total))
	print (f"Number of times 'Bee' was changed to 'Moth': "  + str(total))
	print (f"Number of contractions used: " + str(contraction_total))