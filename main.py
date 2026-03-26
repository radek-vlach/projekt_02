import random # Knihovna pro generování náhodných čísel
import time # Knihovna pro měření času her

# Konstanty
DIGITS_COUNT: int = 4 # Počet cifer v tajném čísle
MAX_ATTEMPTS: int = 10 # Maximální počet opakování hry
SEPARATOR = "-" * 65 # Oddělovač výpisů (65 pomlček)

def generate_secret_number(length: int = DIGITS_COUNT) -> str:
    """Vygeneruje unikátní číslo nezačínající nulou.
       Args:
           length: Počet cifer: výchozí je DIGITS_COUNT.
       Return:
           Řetězec s unikátními ciframi, kde první není nula.
    """
    digits = list("0123456789") # Seznam všech možných cifer
    while True: # "Nekonečná" smyčka dokud není číslo platné
        random.shuffle(digits) # Náhodné promíchání cifer
        secret = "".join(digits[:length]) # Tvorba řetězce z cifer
        if secret[0] != "0": # Kontrola, zda číslo nezačíná nulou
            return secret # Vrátí platné tajné číslo

def validate_input(
    user_input: str,
    length: int = DIGITS_COUNT,
) -> tuple[bool, str]:
    """Validace uživatelského vstupu podle pravidel hry.
       Args:
           user_input: Řetězec zadaný uživatelem.
           length: Požadovaná délka čísla.
       Return:
           Tuple (is_valid: bool, error_message: str).
           Pokud je validní, druhý prvek je prázdný.
    """
    if not user_input.isdigit(): # Kontrola, zda obsahuje pouze číslice
        return False, "Number can only contain digits (0-9)."
    if len(user_input) != length: # Kontrola délky vstupu
        return False, f"Number must be exactly {length} digits long."
    if user_input[0] == "0": # Kontrola nuly na začátku
        return False, "Number cannot start with 0."
    if len(set(user_input)) != length: # set() odstraňuje duplicity
        return False, "All digits must be unique."
    return True, "" # Vstup je platný, vrací prázdnou prázdnou chybovou zprávu

def get_bulls_cows(secret: str, guess: str) -> tuple[int, int]:
    """Spočítá počet bulls a cows pomocí generátorové notace.
       Args:
           secret: Tajné číslo generované počítačem.
           guess: Hádané číslo hráčem.
       Return:
           Tuple (bulls: int, cows: int)
    """
    # Bulls: cifry na správné pozici (paralelní průchod zipem)
    # actual = tajné/skutečné; guess_char = tipované
    bulls = sum(1 for actual, guess_char in zip(secret, guess)
                if actual == guess_char)
    # Cows: cifry v tajném čísle (odečte bulls pro zamezení duplicit)
    cows = sum(1 for guess_char in guess if guess_char in secret) - bulls
    return bulls, cows # Vrací tuple s počty bulls a cows


def play_game() -> int | None:
    """Hlavní smyčka jedné hry. Vrací počet pokusů nebo None při prohře.
       Return:
           Počet pokusů při výhře nebo None při prohře.
    """
    secret = generate_secret_number() # Vygenerování tajného čísla
    attempts = 0 # Počítadlo pokusů (platných tipů)
    start_time = time.time() # Start časovače

    print(f"Hi there!\n" # Uvítací zpráva
          f"{SEPARATOR}\n"
          f"I've generated a random {DIGITS_COUNT} digit number.\n"
          f"Let’s play a bulls and cows game.\n"
          f"{SEPARATOR}")

    while attempts < MAX_ATTEMPTS: # Hlavní herní smyčka (maximálně 10 pokusů)
        # Načtení a oříznutí vstupu o mezery
        guess = input(f"Enter a number:\n{SEPARATOR}\n>>> ").strip()
        is_valid, error = validate_input(guess) # Validace vstupu
        
        if not is_valid: # Neplatný vstup
            print(f"Invalid: {error}\n{SEPARATOR}")
            continue # Pokračování dalším kolem bez inkrementace pokusů

        attempts += 1 # Platný pokus, zvýšení počítadla
        bulls, cows = get_bulls_cows(secret, guess) # Vyhodnocení tipu

        if bulls == DIGITS_COUNT: # Všechny cifry na správné pozici: Výhra!
            elapsed = round(time.time() - start_time, 1) # Celkový čas hry
            print("Correct, you've guessed the right number")
            print(f"In {attempts} {'guess' if attempts == 1 else 'guesses'}!")
            print(f"In {elapsed} seconds!")
            print(SEPARATOR)
            print("That's amazing!")
            return attempts # Vrácení počtu pokusů (výhra)
        
        bull_text = "bull" if bulls == 1 else "bulls" # Gramatika výstupu
        cow_text = "cow" if cows == 1 else "cows"
        print(f"{bulls} {bull_text}, {cows} {cow_text}") # Výpis výsledku

    # Prohra: odhalení tajného čísla
    print(f"Game over! The secret number is: {secret}.")
    return None # Vrácení None (prohra)

def main() -> None:
    """Správa statistik a opakování celé hry."""
    won_attempts = []  # Seznam počtu pokusů vyhraných her
    total_games = 0 # Celkový počet odehraných her
    total_times = [] # Počítadlo délky každé hry v sekundách
    
    while True: # Nekonečná smyčka, dokud ji hráč neukončí
        total_games += 1 # Inkrementace počtu her o jednu
        game_start = time.time() # Start časovače jedné hry
        result = play_game() # Hraní jedné hry
        # result ukládá počet pokusů (int) nebo None (prohra)
        duration = time.time() - game_start # Výpočet délky jedné hry
        total_times.append(duration) # Přidání délky hry pro výpočet průměru
        
        if result is not None: # None = prohra hráče
            won_attempts.append(result) # Uložení počtu pokusů do statistiky
        
        # Výpis statistik po každém kole
        print(f"{SEPARATOR}\nGame Statistics")
        print(f"Games played: {total_games}")
        
        # Výpočet úspěšnosti: (počet výher/celkový počet her) * 100
        win_rate = (len(won_attempts) / total_games) * 100
        print(f"Win rate: {win_rate:.1f}%")
        
        # Pokud je alespoň jedna výhra: spočítání průměrných pokusů na výhru
        if won_attempts: # Kontrola prázdnosti seznamu
            avg_att = sum(won_attempts) / len(won_attempts)
            print(f"Average attempts (wins only): {avg_att:.1f}")
        
        # Výpočet průměrného času ze všech her (součet/počet prvků v seznamu)
        avg_time = sum(total_times) / len(total_times)
        print(f"Average time per game: {avg_time:.1f}s\n{SEPARATOR}")
        
        # Dotaz na další hru
        choice = input("Play again? (y/n): ").strip().lower()
        if choice not in ("y", "yes", ""): # Kontrola vstupu (Enter = ano)
            print("Thanks for playing!")
            break # Ukončení smyčky "while True"

if __name__ == "__main__":
    main() # Spuštění hlavní funkce při přímém spuštění souboru