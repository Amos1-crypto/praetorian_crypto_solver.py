import requests
import time
import base64

BASE = "http://crypto.praetorian.com"
EMAIL = "your_email@example.com"

class PraetorianCryptoAutoSolver:
    def __init__(self):
        self.session = requests.Session()
        self.token = None
        self.headers = {}
    
    def authenticate(self):
        """Get JWT Token - Praetorian official API flow [citation:2]"""
        resp = self.session.post(f"{BASE}/api-token-auth/", json={"email": EMAIL})
        resp.raise_for_status()
        self.token = resp.json()["token"]
        self.headers = {"Authorization": f"JWT {self.token}"}
        print(f"[+] Authenticated. Token acquired.")
    
    def get_challenge(self, level):
        """Pull a new challenge for the specified level"""
        # Rate limit: max 1 req/sec [citation:2]
        time.sleep(1)  
        resp = self.session.get(f"{BASE}/challenge/{level}/", headers=self.headers)
        return resp.json()
    
    def submit_guess(self, level, guess):
        """Submit answer, return hash if correct"""
        time.sleep(1)
        resp = self.session.post(
            f"{BASE}/challenge/{level}/", 
            headers=self.headers, 
            json={"guess": guess}
        )
        return resp.json()
    
    def solve_level(self, level, solver_func):
        """
        Core abstraction: pass in a solver function to handle specific levels
        solver_func receives challenge data, returns a guess string
        """
        chal = self.get_challenge(level)
        print(f"[*] Level {level} challenge: {chal.get('challenge', '')[:50]}...")
        
        guess = solver_func(chal)
        if guess:
            result = self.submit_guess(level, guess)
            if "hash" in result:
                print(f"[+] Level {level} SOLVED! Hash: {result['hash'][:30]}...")
                return result['hash']
        print(f"[-] Level {level} failed.")
        return None
    
    def get_current_hash(self):
        """Get hash of current highest level"""
        resp = self.session.get(f"{BASE}/hash/", headers=self.headers)
        return resp.json()

# Demo: solver skeleton (you need to implement the actual crypto attack logic)
def solver_level1_stub(challenge_data):
    """
    Placeholder: you need to analyze the challenge string, 
    perform steganography/crypto attack, and return the password.
    """
    raw = challenge_data.get("challenge", "")
    # Your actual attack code goes here (e.g., Base64 decode, XOR, frequency analysis, etc.)
    # return "DecryptedPassword" 
    return None

if __name__ == "__main__":
    bot = PraetorianCryptoAutoSolver()
    bot.authenticate()
    
    # Example: manually test level 1
    # hash_val = bot.solve_level(1, solver_level1_stub)
    
    # Print current progress
    print(bot.get_current_hash())
