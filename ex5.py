f = open("story.txt", "w")

f.write("The sun is bright.\n")
f.write("Hello everyone.\n")
f.write("Today is Monday.\n")
f.write("Python is easy.\n")
f.write("This is a story.\n")

f.close()

count = 0

f = open("story.txt", "r")

for line in f:
    if not line.startswith('T'):
        count += 1

f.close()

print("Number of lines:", count)