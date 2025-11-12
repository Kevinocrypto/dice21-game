# main.py
from game import Game

def main():
    game = Game()
    print("Välkommen till Tärningsspelet 21!")

    while True:
        game.play_round()
        again = input("\nSpela igen? (j/n): ").lower().strip()
        if again != 'j':
            break

    game.save_highscore()
    print("Tack för att du spelade! Highscore sparad.")

if __name__ == "__main__":
    main()
