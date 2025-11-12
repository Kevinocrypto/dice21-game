# game.py
from player import Player
import os

class Game:
    def __init__(self):
        self.player = Player("Spelare")
        self.dealer = Player("Dealer")
        self.highscore_file = "highscore.txt"
        self.load_highscore()

    def load_highscore(self):
        """Läs in highscore från fil om den finns"""
        if os.path.exists(self.highscore_file):
            try:
                with open(self.highscore_file, "r") as f:
                    lines = f.readlines()
                    if len(lines) >= 2:
                        self.player.wins = int(lines[0].strip())
                        self.dealer.wins = int(lines[1].strip())
            except:
                self.player.wins = 0
                self.dealer.wins = 0
        else:
            self.player.wins = 0
            self.dealer.wins = 0

    def save_highscore(self):
        """Spara highscore till fil"""
        try:
            with open(self.highscore_file, "w") as f:
                f.write(f"{self.player.wins}\n{self.dealer.wins}")
        except:
            print("Kunde inte spara highscore.")

    def print_scores(self):
        """Visa ställningen"""
        print(f"\nStällning: Spelare {self.player.wins} - Dealer {self.dealer.wins}")

    def play_round(self):
        """Spela en omgång"""
        self.player.reset()
        self.dealer.reset()

        print("\n" + "="*30)
        print("NY RUNDA")
        print("="*30)

        # === SPELARENS TUR ===
        while True:
            print(f"\nDin poäng: {self.player.score}")
            action = input("Vill du rulla (r) eller stanna (s)? ").strip().lower()

            if action not in ['r', 's']:
                print("→ Skriv 'r' eller 's'!")
                continue

            if action == 'r':
                roll = self.player.roll()
                print(f"Du slog: {roll} → Total: {self.player.score}")
                if self.player.is_bust():
                    print("ÖVER 21! Du förlorade!")
                    self.dealer.wins += 1  # FIXAT: var "de castles"
                    self.print_scores()
                    return
            else:
                break

        # === DEALERNS TUR ===
        print(f"\nDealern har: {self.dealer.score}")
        while self.dealer.score < 17:
            roll = self.dealer.roll()
            print(f"Dealern slog: {roll} → Total: {self.dealer.score}")
            if self.dealer.is_bust():
                print("Dealern över 21! DU VANN!")
                self.player.wins += 1
                self.print_scores()
                return

        # === AVGÖR VINNARE ===
        print(f"\nSLUTRESULTAT:")
        print(f"Du: {self.player.score} | Dealer: {self.dealer.score}")

        if self.player.score > self.dealer.score:
            print("DU VANN!")
            self.player.wins += 1  # FIXAT: var "SELF"
        elif self.player.score < self.dealer.score:
            print("Dealern vann!")
            self.dealer.wins += 1
        else:
            print("OAVGJORT!")

        self.print_scores()
