import stdio # imports library for output
import stdrandom # imports library for random number generator

ranks = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"] #list of ranks
suits = ["Clubs", "Diamonds", "Hearts", "Spades"] #list of suits

rank = stdrandom.choice(ranks) #chooses random rank
suit = stdrandom.choice(suits) #chooses random suit

stdio.writeln(f"{rank} of {suit}") #prints random card