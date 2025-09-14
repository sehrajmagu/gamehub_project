import random
import sys
import pygame
import time
import pickle


# ========== LOGIN SYSTEM ==========

def read_user_credentials():
    try:
        with open("login.txt", "r") as file:
            lines = file.readlines()
            user_credentials = {line.split()[0]: line.split()[1].strip() for line in lines}
            return user_credentials
    except FileNotFoundError:
        return {}


def write_user_credentials(user_credentials):
    with open("login.txt", "w") as file:
        for username, password in user_credentials.items():
            file.write(f"{username} {password}\n")


def register():
    username = input("Enter a new username: ")
    password = input("Enter a password: ")
    user_credentials = read_user_credentials()

    if username in user_credentials:
        print("Username already exists. Try a different one.")
    else:
        user_credentials[username] = password
        write_user_credentials(user_credentials)
        print("Registration Successful")


def login():
    attempts_left = 3
    user_credentials = read_user_credentials()

    while attempts_left > 0:
        username_input = input("Enter your username: ")
        password_input = input("Enter your password: ")

        if username_input in user_credentials and user_credentials[username_input] == password_input:
            print("Login Successful!")
            return True, username_input
        else:
            attempts_left -= 1
            print(f"Invalid credentials. {attempts_left} attempts left.")

    print("Too many failed login attempts. Exiting.")
    return False, None


# ========== WORDLE ==========

def choose_word():
    word_list = ["break", "rocky", "cloud", "space", "onion", "above", "grape", "honey", "again", "lemon"]
    return random.choice(word_list)


def display_word(word, guessed_letters):
    display = ""
    for letter in word:
        display += letter if letter in guessed_letters else "_"
    return display


def wordle():
    word = choose_word()
    guessed_letters = []
    attempts = 6

    print("Welcome to Wordle! Guess the 5-letter word. Good luck!")

    while True:
        print("\nWord:", display_word(word, guessed_letters))
        print("Guessed letters:", " ".join(guessed_letters))
        guess = input("Guess a letter: ").lower()

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            if display_word(word, guessed_letters) == word:
                print("\nCongratulations! You guessed the word:", word)
                break
        else:
            attempts -= 1
            print(f"\nIncorrect guess. You have {attempts} attempts remaining.")
            if attempts == 0:
                print("Game over. The word was:", word)
                break


# ========== ADVENTURE GAME UTILITIES ==========

def save_game(filename, data):
    with open(filename, 'wb') as file:
        pickle.dump(data, file)


def load_game(filename):
    try:
        with open(filename, 'rb') as file:
            data = pickle.load(file)
            return data
    except FileNotFoundError:
        print("No saved game found.")
        return None


def fight_guardian():
    player_health = 100
    guardian_health = 120

    print("A powerful guardian emerges to protect the artifact!")

    while True:
        print(f"Your Health: {player_health} | Guardian's Health: {guardian_health}")
        time.sleep(1)

        print("\nWhat do you do?")
        print("1. Attack")
        print("2. Retreat")
        choice = input("> ")

        if choice == '1':
            player_attack = random.randint(15, 30)
            guardian_attack = random.randint(15, 30)

            print(f"You strike the guardian and deal {player_attack} damage!")
            guardian_health -= player_attack

            if guardian_health <= 0:
                print("You defeated the guardian and secured the artifact!")
                return True

            print(f"The guardian counterattacks, dealing {guardian_attack} damage!")
            player_health -= guardian_attack

            if player_health <= 0:
                print("You were defeated by the guardian...")
                return False

        elif choice == '2':
            print("You wisely retreat from the battle!")
            return False
        else:
            print("Invalid choice. Try again.")


def play_game():
    global story
    game_state = {'current_scene': 'start'}

    while True:
        current_scene = game_state['current_scene']
        print("\n" + story[current_scene]["text"])
        time.sleep(1)

        if current_scene == "fight_guardian":
            result = fight_guardian()
            if result:
                print("You obtained the ancient artifact!")
            else:
                print("Returning to start.")
            game_state['current_scene'] = 'start'
            continue

        if not story[current_scene]["choices"]:
            print("The story ends here.")
            break

        print("\nChoices:")
        for choice in story[current_scene]["choices"]:
            print(f"- {choice.capitalize()}")

        user_input = input("Choose your path (or type 'save'/'load'): ").lower()

        if user_input == "save":
            save_game("adventure_game_save.dat", game_state)
            print("Game saved!")
        elif user_input == "load":
            loaded = load_game("adventure_game_save.dat")
            if loaded:
                game_state = loaded
                print("Game loaded!")
        elif user_input in story[current_scene]["choices"]:
            game_state['current_scene'] = story[current_scene]["choices"][user_input]
        else:
            print("Invalid choice. Try again.")


# ========== STORY DICTIONARY ==========

story = {
    "start": {
        "text": "You wake up in a mysterious forest. You see a path to the left and a cave to the right. (Type 'save' at any point.)",
        "choices": {"path": "follow_path", "cave": "enter_cave"}
    },
    "follow_path": {
        "text": "You find a village. There is a tavern and a magical spring.",
        "choices": {"tavern": "visit_tavern", "spring": "visit_spring"}
    },
    "enter_cave": {
        "text": "You enter a dark cave. There's a light at the end.",
        "choices": {"explore": "explore_cave", "return": "start"}
    },
    "visit_tavern": {
        "text": "The tavern is lively. You meet a mysterious traveler.",
        "choices": {"talk": "talk_to_traveler", "leave": "ignore"}
    },
    "visit_spring": {
        "text": "The magical spring has healing powers.",
        "choices": {"drink": "drink_spring_water", "leave": "follow_path"}
    },
    "explore_cave": {
        "text": "You find treasure! But the cave is collapsing.",
        "choices": {"take_treasure": "take_treasure", "escape": "start"}
    },
    "talk_to_traveler": {
        "text": "The traveler warns you of a danger.",
        "choices": {"heed_warning": "heed_warning", "ignore": "ignore"}
    },
    "take_treasure": {
        "text": "You grab the treasure and escape!",
        "choices": {"explore_more": "explore_more", "escape": "start"}
    },
    "explore_more": {
        "text": "You find a hidden chamber behind the chest.",
        "choices": {"enter_chamber": "enter_chamber", "leave": "start"}
    },
    "enter_chamber": {
        "text": "You find an artifact. A guardian appears!",
        "choices": {"fight": "fight_guardian", "flee": "start"}
    },
    "fight_guardian": {
        "text": "",
        "choices": {}
    },
    "heed_warning": {
        "text": "You take another path and find a hidden passage.",
        "choices": {"follow": "different_path"}
    },
    "different_path": {
        "text": "You encounter a magical portal.",
        "choices": {"enter_portal": "enter_portal", "avoid_portal": "avoid_portal"}
    },
    "enter_portal": {
        "text": "You enter a new realm!",
        "choices": {}
    },
    "avoid_portal": {
        "text": "You avoid it and move on. Danger follows...",
        "choices": {}
    },
    "ignore": {
        "text": "You reach a dungeon and meet the guardian!",
        "choices": {"fight": "fight_guardian", "flee": "start"}
    },
    "drink_spring_water": {
        "text": "You feel refreshed.",
        "choices": {"return": "start"}
    }
}

def jump_box():
    

    pygame.init()

    WIDTH, HEIGHT = 800, 300
    FPS = 60
    GRAVITY = 0.6

    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    GRAY = (200, 200, 200)

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Jump Box")
    clock = pygame.time.Clock()

    # Player
    player_width, player_height = 40, 40
    player_x = WIDTH // 4
    player_y = HEIGHT - player_height - 50
    player_y_velocity = 0
    is_jumping = False

    # Obstacle
    obstacle_width, obstacle_height = 20, 60
    obstacle_x = WIDTH + 20
    obstacle_y = HEIGHT - obstacle_height - 50
    obstacle_velocity = 8
    obstacle_passed = False

    # Score
    score = 0
    font = pygame.font.Font(None, 36)
    player_name = input("Enter your name: ")
    print("Game starting shortly...")
    import time
    time.sleep(2)

    def save_score(scores):
        try:
            with open('scores.dat', 'wb') as file:
                import pickle
                pickle.dump(scores, file)
        except Exception as e:
            print(f"Error occurred: {e}")

    def load_high_scores():
        try:
            with open('scores.dat', 'rb') as file:
                import pickle
                return pickle.load(file)
        except FileNotFoundError:
            return []

    def display_high_scores(scores):
        if scores:
            print("\nTop 5 High Scores:")
            for idx, entry in enumerate(scores[:5], start=1):
                if isinstance(entry, tuple) and len(entry) >= 2:
                    print(f"{idx}. {entry[0]}: {entry[1]}")
                else:
                    print(f"{idx}. Invalid Entry")
        else:
            print("\nNo high scores yet.")

    high_scores = load_high_scores()

    running = True
    while running:
        screen.fill(WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        if not is_jumping and keys[pygame.K_SPACE]:
            is_jumping = True
            player_y_velocity = -10

        if is_jumping:
            player_y += player_y_velocity
            player_y_velocity += GRAVITY
            if player_y >= HEIGHT - player_height - 50:
                player_y = HEIGHT - player_height - 50
                is_jumping = False

        obstacle_x -= obstacle_velocity

        if (
            obstacle_x < player_x + player_width and
            obstacle_x + obstacle_width > player_x and
            player_y + player_height > obstacle_y
        ):
            if player_y + player_height - 5 < obstacle_y:
                pass
            else:
                running = False

        if obstacle_x + obstacle_width < player_x and not obstacle_passed:
            obstacle_passed = True
            score += 1

        if obstacle_x < -obstacle_width:
            obstacle_x = WIDTH + random.randint(100, 300)
            obstacle_passed = False

        pygame.draw.rect(screen, BLACK, (player_x, player_y, player_width, player_height))
        pygame.draw.rect(screen, GRAY, (obstacle_x, obstacle_y, obstacle_width, obstacle_height))

        text = font.render("Score: " + str(score), True, BLACK)
        screen.blit(text, (10, 10))

        pygame.display.flip()
        clock.tick(FPS)

    # Save high score
    high_scores.append((player_name, score))
    high_scores.sort(key=lambda x: x[1], reverse=True)
    save_score(high_scores)
    display_high_scores(high_scores)

    pygame.quit()


def racing_game():

    def print_track(players):
        track_length = 20
        for player, position in players.items():
            track = ''.join(['X' if l == position else '-' for l in range(track_length)])
            print(f"{player}: {track}")

    def race(players):
        winner = None
        while not winner:
            print("\nLet's race!")
            print_track(players)
            for player in players.keys():
                input(f"{player}, press Enter to move:")
                try:
                    speed = int(input(f"{player}, select your speed (1-3): "))
                    if speed not in [1, 2, 3]:
                        speed = 1
                except:
                    speed = 1

                progress = random.randint(1, 3) * speed
                luck = random.randint(1, 3)
                players[player] += progress + luck

                if players[player] >= 20:
                    winner = player
                    break

            time.sleep(0.5)
            print("\033[H\033[J")  # Clear screen

        print(f"\n🏁 Congratulations, {winner} wins the race!")

    player1 = input("Enter name of first player: ")
    player2 = input("Enter name of second player: ")
    player3 = input("Enter name of third player: ")

    players = {
        player1: 0,
        player2: 0,
        player3: 0
    }

    race(players)


# ========== GAME HUB ==========

def game_hub(username):
    print(f"\nWelcome to the Game Hub, {username}!")
    print("\n1. Wordle\n2. Adventure Game\n3. Jump Box\n4. Racing Game\n")
    try:
        a = int(input("Enter the number of the game you'd like to play: "))
        if a == 1:
            wordle()
        elif a == 2:
            play_game()
        elif a == 3:
            jump_box()
        elif a == 4:
            racing_game()
        else:
            print("Invalid choice.")
    except ValueError:
        print("Please enter a valid number.")


# ========== MAIN MENU ==========

if __name__ == "__main__":
    print("1. Login\n2. Register")
    try:
        choice = int(input("Select an option: "))
        if choice == 1:
            logged_in, current_user = login()
        elif choice == 2:
            register()
            logged_in, current_user = login()
        else:
            print("Invalid Choice. Exiting.")
            sys.exit()

        if logged_in:
            game_hub(current_user)
    except ValueError:
        print("Please enter a valid number.")
