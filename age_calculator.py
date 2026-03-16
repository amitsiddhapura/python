age = int(input("How old are you?\n"))

decades = int(age/10);

years = age % 10;

output = "You are " + str(decades) + " decades and " + str(years) + " old"

print(output)