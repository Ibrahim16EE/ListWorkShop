import data
import show
import random

temperatures = [12, 18, 30, 48, 72]

print(temperatures)
print(len(temperatures))

cities = ["Gothenburg", "Los Angeles", "Madrid", "London", "Berlin"] 
print(cities)
print(len(cities))



my_interests = ["Technology", "Cars", "Football", "Food", "Travel"]

print(my_interests)
print(len(my_interests))



print(my_interests[0])
print(my_interests[2])
print(my_interests[-1])


temperatures = data.get_temperatures()
print(temperatures)
show.show_temperatures(temperatures)
show.show_temperature_stats(temperatures)
print("Antal temperaturer:", len(temperatures))
print("Högsta temperatur:", max(temperatures))
print("Lägsta temperatur:", min(temperatures))
mean_temperature = sum(temperatures) / len(temperatures)
print("Medeltemperatur:", mean_temperature)

print("Temperaturer över medelvärdet:")

for temperature in temperatures:
    if temperature > mean_temperature: 
        print(temperature)

cities = data.get_cities()
print(cities)

games = data.get_games()
show.show_games(games)
print(len(games))


shopping_list = data.get_shopping_list()
print(shopping_list)


scores = data.get_scores()
print(scores)

print("Alla poang!")

for score in scores:
    print(score)

print("Dubbla Poang!")

for score in scores:
    print(score * 2)


print("Poang över 50!")

for score in scores:
    if score > 50:
        print(score)


print("sortering med sorted():")
print(sorted(temperatures))

print("Original efter sorted():")
print(temperatures)

temperatures.sort()

print("Original eller sort():")
print(temperatures)

collected_scores = data.collect_scores()
print("Alla poang:", collected_scores)
print("Högsta poang:", max(collected_scores))
print("Lägsta poang:", min(collected_scores))
print("Genomsnitt", sum(collected_scores) / len (collected_scores))


events = data.get_events()

random_event = random.choice(events)

print("Slumpmässing händelse!")
print(random_event)

print("Flera slumpmässiga händelser:")

for i in range(3):
    random_event = random.choice(events)
    print(random_event)