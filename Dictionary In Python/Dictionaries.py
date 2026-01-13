#Combining two lists into a dictionary without zip()
#Using for loops, list indexes, and adding a key:value pair to the dictionary.
animal = ["elephant", "lion", "hyena", "baboon", "leopard"]
distance = [103, 44, 45, 45, 55]

animal_distance ={}

for i in range (len(animal)):
    animal_distance[animal[i]]= distance[i]
print(animal_distance)

animal_distance ["cheetah"] = 34
print(animal_distance)

#combining lsist into a dictionary using zip()

new_animal_distance = dict(zip(animal, distance))
print(f"The new animal distance is {new_animal_distance}")
