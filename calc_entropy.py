# calc_entropy.py
import math, csv

# define sample data (you can load from CSV instead)
samples = [
  ("password","password",26),
  ("password123","password123",36),
  ("Password123","Password123",62),
  ("P@ssw0rd2024!","P@ssw0rd2024!",95),
  ("7wkoJsFO8QXdk6M7","7wkoJsFO8QXdk6M7",62),
  ("Sv5LxdTyNgYKNxwg","Sv5LxdTyNgYKNxwg",62),
  ("revise's robocall unstuck suet","revise's robocall unstuck suet",7776)  # Diceware wordlist size
]

rates = {
  "online_100s": 100.0,
  "offline_gpu_1e9s": 1e9,
  "cluster_1e12s": 1e12
}

def entropy_bits(length, pool):
    return length * math.log2(pool)

for label, pwd, pool in samples:
    length = len(pwd)
    e = entropy_bits(length, pool)
    guesses = 2**e
    print(f"{label}: length={length}, pool={pool}, entropy={e:.2f} bits")
    for name, rate in rates.items():
        secs = guesses / rate
        years = secs / (60*60*24*365)
        print(f"  {name}: {secs:.3e} sec ≈ {years:.3e} years")
    print()
