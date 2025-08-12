#  Task 6: Password Strength Analysis

##  Objective
The goal of this task is to **generate different types of passwords**, calculate their **entropy**, check their strength using **online password checkers**, and compare the results to understand how password length, complexity, and randomness affect security.

---

##  Tools & Technologies Used

- **Linux Commands:**
  - `openssl` → Generate base64 random passwords
  - `pwgen` → Generate strong random passwords
  - `shuf` → Create passphrase-style passwords
  - `nano` / `touch` → Manage text files
- **Python** → Custom entropy calculation script
- **Online Tools:**
  - [Security.org Password Strength Checker](https://security.org/password-strength/)
  - [Kaspersky Password Checker](https://password.kaspersky.com/)
- **Other:**
  - `nano` → File editing
  - `screenshots` → Evidence of results

---

##  Repository Structure

Task-6-Password-Strength/
├── passwords_samples.txt # List of all test passwords
├── calc_entropy.py # Python script to calculate entropy
├── entropy_examples.txt # Output of entropy calculation
├── passwords_results.csv # Final results comparison
├── screenshots/ # Folder containing screenshots from online checkers
│ ├── secorg_random.png
│ ├── secorg_weak.png
│ ├── kaspersky_random.png
│ ├── kaspersky_weak.png


---

##  Steps Performed

### **1. Generated Test Passwords**

**Random Base64 (OpenSSL)**  
```bash
openssl rand -base64 12

Example Output:
7wkoJsFO8QXdk6M7

Strong Random Password (pwgen)

pwgen -s 16 1

Example Output:
Sv5LxdTyNgYKNxwg

Passphrase (4 random words)

shuf -n 4 /usr/share/dict/words | tr '\n' ' '

Example Output:
revise's robocall unstuck suet
2. Created passwords_samples.txt

This file contains:

123456
password
admin123
7wkoJsFO8QXdk6M7
Sv5LxdTyNgYKNxwg
revise's robocall unstuck suet

3. Wrote Python Script for Entropy Calculation

calc_entropy.py

import math

def entropy(password):
    charset = 0
    if any(c.islower() for c in password):
        charset += 26
    if any(c.isupper() for c in password):
        charset += 26
    if any(c.isdigit() for c in password):
        charset += 10
    if any(not c.isalnum() for c in password):
        charset += 32  # approx special chars
    return len(password) * math.log2(charset)

with open("passwords_samples.txt") as f:
    for pwd in f.read().splitlines():
        print(f"{pwd} -> {entropy(pwd):.2f} bits")

Run Script

python3 calc_entropy.py > entropy_examples.txt

4. Tested in Online Password Checkers

    Security.org

        Entered each password, noted the strength score and estimated crack time

        Saved screenshots in screenshots/

    Kaspersky

        Checked the same passwords

        Saved screenshots in screenshots/

5. Compiled Results into CSV

passwords_results.csv
Label	Password	Length	Char Classes	Entropy Bits	Security.org Score	Crack Time (Online)	Kaspersky Score	Crack Time (Offline)	Notes
weak_numeric	123456	6	digits	19.93	Weak	Instant	Weak	<1 sec	Common password
weak_common	password	8	lowercase	37.6	Weak	<1 sec	Weak	<1 sec	Very common
random_base64	7wkoJsFO8QXdk6M7	16	upper/lower/digits	96.3	Very Strong	1e17 years	Very Strong	1e9 years	Randomly generated
random_pwgen	Sv5LxdTyNgYKNxwg	16	upper/lower/digits	96.3	Very Strong	1e17 years	Very Strong	1e9 years	Generated via pwgen
passphrase	revise's robocall unstuck suet	28	lower+special+space	~148	Strong	>10^20 years	Strong	>10^15 years	Passphrase style
 Observations

    Longer passwords exponentially increase entropy and security.

    Randomly generated passwords from openssl or pwgen had the highest scores.

    Passphrases are very strong if long enough but more memorable than complex random strings.

    Common passwords fail instantly even with moderate entropy.

 Recommendations

    Use at least 12–16 characters with a mix of upper/lowercase, numbers, and symbols.

    Avoid dictionary words, names, or predictable patterns.

    Consider passphrases for memorability.

    Use a password manager to store complex passwords.

 Screenshots
Screenshot	Description
screenshots/secorg_random.png	Security.org result for strong random password
screenshots/secorg_weak.png	Security.org result for weak password
screenshots/kaspersky_random.png	Kaspersky result for strong password
screenshots/kaspersky_weak.png	Kaspersky result for weak password
 References

    Security.org Password Strength Test

    Kaspersky Password Checker

    OWASP Password Guidelines
