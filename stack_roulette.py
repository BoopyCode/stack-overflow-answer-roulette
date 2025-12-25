#!/usr/bin/env python3
# Stack Overflow Answer Roulette - Because who needs relevant solutions?

import random
import webbrowser
import sys
from datetime import datetime

# The wisdom of the ancients (or at least 2012)
QUERIES = [
    "jquery fadeout not working",
    "php mysql injection safe",
    "angularjs vs backbone",
    "why is my div not centering",
    "python 2.7 print syntax error",
    "best way to parse xml in java",
    "how to make flash website",
    "ie6 css hack transparent png",
    "silverlight alternative 2023",
    "wordpress custom loop pagination",
    "vb6 database connection string",
    "perl cgi security headers",
    "fortran 77 array dimensions",
    "cobol mainframe file handling"
]

# Because Stack Overflow's search is too... functional
STACK_URLS = [
    "https://stackoverflow.com/questions/11227809/why-is-processing-a-sorted-array-faster-than-an-unsorted-array",
    "https://stackoverflow.com/questions/194812/list-of-freely-available-programming-books",
    "https://stackoverflow.com/questions/388242/the-definitive-c-book-guide-and-list",
    "https://stackoverflow.com/questions/1711/what-is-the-single-most-influential-book-every-programmer-should-read",
    "https://stackoverflow.com/questions/184618/what-is-the-best-comment-in-source-code-you-have-ever-encountered",
    "https://stackoverflow.com/questions/234075/what-is-your-best-programmer-joke",
    "https://stackoverflow.com/questions/1732348/regex-match-open-tags-except-xhtml-self-contained-tags",
    "https://stackoverflow.com/questions/1642028/what-is-the-name-of-the-operator"
]

# The main event - where dreams of productivity go to die
def spin_roulette():
    print("\n🎰 Stack Overflow Answer Roulette 🎰")
    print("Spinning the wheel of outdated wisdom...\n")
    
    # 50/50 chance: random query vs legendary irrelevant answer
    if random.random() > 0.5:
        query = random.choice(QUERIES)
        print(f"🔍 Searching for: '{query}'")
        print(f"📅 (Probably asked in {random.randint(2008, 2015)})\n")
        url = f"https://stackoverflow.com/search?q={query.replace(' ', '+')}"
    else:
        url = random.choice(STACK_URLS)
        print("✨ You hit the JACKPOT!")
        print("🏆 Awarded: Legendary Irrelevant Answer\n")
    
    print(f"🌐 Opening: {url}")
    print("\nGood luck! May the odds be ever in your... oh who are we kidding.")
    
    # The point of no return
    webbrowser.open(url)
    
    # Bonus: Random productivity tip (guaranteed useless)
    tips = [
        "Pro tip: The answer is probably deprecated!",
        "Remember: The top answer has 2k upvotes from 2011!",
        "Hint: Check if the library still exists!",
        "Fun fact: This worked in IE6!"
    ]
    print(f"\n💡 {random.choice(tips)}")

# Because every script needs a main guard, even pointless ones
if __name__ == "__main__":
    try:
        spin_roulette()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("This is fine. Everything is fine.")
        sys.exit(1)