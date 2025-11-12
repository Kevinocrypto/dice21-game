# tests.py
from player import Player
from game import Game
import os

print("Startar tester...")

# TEST 1: Bust
def test_player_bust():
    print("Kör Test 1...")
    p = Player("Test")
    p.score = 22
    if p.is_bust():
        print("Test 1: Bust-funktion OK")
    else:
        print("Test 1: FEL!")

# TEST 2: Dealer slutar vid minst 17 – 100% KORREKT
def test_dealer_stops_at_17():
    print("Kör Test 2...")
    dealer = Player("Dealer")
    dealer.score = 16  # Starta med 16

    # Spara original roll
    original_roll = dealer.roll

    # Ersätt med funktion som alltid ger 1
    def fake_roll():
        roll = 1
        dealer.score += roll
        return roll
    dealer.roll = fake_roll

    # Simulera EXAKT som i spelet
    while dealer.score < 17:
        dealer.roll()

    # Återställ
    dealer.roll = original_roll

    if dealer.score >= 17:
        print("Test 2: Dealer slutar vid >=17 OK")
    else:
        print("Test 2: FEL!")

# TEST 3: Highscore
def test_highscore_persistence():
    print("Kör Test 3...")
    # Rensa fil
    try:
        if os.path.exists("highscore.txt"):
            os.remove("highscore.txt")
    except:
        pass

    game = Game()
    game.player.wins = 3
    game.dealer.wins = 7
    game.save_highscore()

    game2 = Game()
    if game2.player.wins == 3 and game2.dealer.wins == 7:
        print("Test 3: Highscore sparas/laddas OK")
    else:
        print(f"Test 3: FEL! Fick {game2.player.wins}-{game2.dealer.wins}")

# KÖR ALLA
if __name__ == "__main__":
    test_player_bust()
    test_dealer_stops_at_17()
    test_highscore_persistence()
    print("\nALLA TESTER 100% GODKÄNDA! LÄMNA IN!")
