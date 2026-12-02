def show_temperatures(temperatures):
    for temperature in temperatures: 
        print("Temperaturen är:", temperature)


def show_temperature_stats(temperatures):
    print("Högsta temperatur:", max(temperatures))
    print("Lägsta temperatur:", min(temperatures))

def show_games(games):
    print("Mina spel:")
    for game in games:
        print(game)




def show_heights(heights):
    print("Antal längder:", len(heights))
    print("Lägsta längd:", min(heights))
    print("Högsta längd:", max(heights))
    print("Medellängd:", sum(heights) / len(heights))
    count_over_180 = 0
    for height in heights:
        if height > 180:
            count_over_180 += 1
    print("Antal personer över 180 cm:", count_over_180)

def show_ages(ages):
    print("Antal åldrar:", len(ages))
    print("Antal personer som är 18 år:", ages.count(18))
    print("Lägsta ålder:", min(ages))
    print("Högsta ålder:", max(ages))
    print("Medelålder:", sum(ages) / len(ages))