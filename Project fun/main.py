import time 
import sys
def print_lyrics():
    lyrics = [
        "Zaalim zamane se banti nahi",
        "Qismat yeh saazishein karti rahi",
        "Sabko banaya jab jodon mein Maalik",
        "Tou meri wafa kyun tarapti rahi",
        "Kya meri dua mei asar hi nahi",
        "Kya meri wajah se bani ajnabi",
        "Ya mere ilawa koi aur tha yahan",
        "Kyun mujhse ki baatein yahan chhupti rahein",
    ]

    delays = [0.001,0.001, 0.001, 0.001,0.001, 0.001, 0.001, 0.001]

    print("Not Enough: \n")
    time.sleep(1.2)

    for i,line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.1)
        print()
        time.sleep(delays[i])
    
print_lyrics()             