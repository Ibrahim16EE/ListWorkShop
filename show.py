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