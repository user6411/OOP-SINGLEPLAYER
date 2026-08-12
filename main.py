import datetime
import time


class Rules:
    skill_sets = ['fighter', 'mage', 'demon', 'archer']
    def __init__(self):
        self.timestamp = datetime.datetime.now()
        
class Player:

    def __init__(self, name):

        self.rules = Rules()
        self.name = name
        self.xp = 0
        self.lvl = 1
        self.player_info = {}
        self.creation_time = datetime.datetime.strftime(self.rules.timestamp, '%d/%m/%Y')
        self.required_xp = 2

        

    
        

    def pick_skill_set(self, skill_set):
        if not isinstance(skill_set, str):
            return 'Skillset can be of str type only!'

        if not skill_set.strip():
            return 'Skillset must have a name'
            
        clean_skill_set = skill_set.lower().strip()
        if not clean_skill_set in Rules.skill_sets:
            return 'Cant equip non existent skill set'
        
        self.player_info[self.name] = clean_skill_set.upper()
        return f"--- Character created: {self.player_info} --- Creation time: [{self.creation_time}]"

    def attack(self, enemy):
        if enemy.health <= 0:
            return 'Cant attack a defeated enemy!'

        enemy.health -= 1
        self.xp += 1

        if enemy.health == 0:
            Stats.enemies_defeated += 1
            return f'Enemies defeated: {Stats.enemies_defeated}'

        
        return f"{enemy.type} - 1hp Enemy health: [{enemy.health}] Player XP: {self.xp}"



    def upgrade(self):
            
            if self.xp < self.required_xp:
                return f"Missing required XP for upgrade: {self.xp} / {self.required_xp}"
                
    
            if self.xp >= self.required_xp:
                self.xp -= self.required_xp
                self.lvl += 1
                self.required_xp += 2
                return f"--- Upgraded {self.name} ---  | New LVL: {self.lvl}"


    def show_stats(self):
            return f"\n----- STATS -----\n\n- Name -  {self.name}\n- Experience -  {self.xp}\n- Level -  {self.lvl}\n- Enemies Defeated -  {Stats.enemies_defeated}\n- Creation Time -  {self.creation_time}\n"




class Stats:
    enemies_defeated = 0

    
class Enemy:
    def __init__(self):
        
        self.type = '😈'
        self.health = 2
        

    def make_new(self):
        
        if self.health > 0:
            return "You still have remaining enemies!"

        print('🪦  Enemy defeated, new enemy incoming...')
        
        new_enemy = Enemy()
        new_enemy.health += 2

        print(f"{new_enemy.type} | Health: {new_enemy.health} | Defeated: {Stats.enemies_defeated}")

        return new_enemy




valid_options = ['1', '2', '3', '4', '5']
create_character = False
create_enemy = False

while True:
    user = input('--- Menu ---\n1. RULES\n2. CREATE CHARACTER\n3. CREATE ENEMY\n4. PERFORM ACTION\n5. EXIT\n')
    if not user in valid_options:
        print('Pick a valid option')
        continue

    elif user == str(5):
        print('Goodbye')
        break

    elif user == str(1):
        
        print(
            f"--- RULES ---\n"
            f"SKILL SETS => {Rules.skill_sets}\n\n"
            f"1. Create your character by choosing a name and a skill set.\n"
            f"2. Attack enemies to deal 1 damage and gain 1 XP.\n"
            f"3. You cannot attack an enemy after its health reaches 0.\n"
            f"4. Defeat an enemy to create a new enemy with increased health.\n"
            f"5. Every defeated enemy increases the defeated-enemy counter by 1.\n"
            f"6. Use XP to upgrade your character.\n"
            f"7. Each upgrade increases your level by 1.\n"
            f"8. The XP required for each upgrade increases by 2.\n"
            f"9. Upgrading consumes the required amount of XP.\n"
            f"10. View your character's stats at any time.\n"
            f"11. Choose EXIT from the menu to close the game."
        )

    elif user == str(2):
        while True:
            create_character = input('--- CREATE CHARACTER ---\n\n')
            if not create_character.strip():
                print('Character must have a name')
                continue

            if not any(char.isalpha() for char in create_character):
                print('Character name must contain letters')
                continue

            
            character = Player(create_character)
            create_character = True

            date = character.creation_time

            pick = input(f'Pick a skillset: {Rules.skill_sets}\n\n').lower().strip()
            if not pick in Rules.skill_sets:
                 print('Pick an existing skill set')
                 continue

            character.player_info[character.name] = pick #could make the value skill set instead 
            
            print(f"{character.name}\nCreated: {date}\nCLASS: {pick}\nXP: {character.xp}\nLVL: {character.lvl}")
            break


                 
                 


    elif user == str(3):
         while True:
                    create_enemy = input('--- CREATE ENEMY --- (PRESS M)\n\n').lower().strip()
                    
                    if create_enemy != 'm':
                         continue

                    else:
                        print('Creating your enemy, please wait...\n')
                        pause = time.sleep(3)

                        enemy = Enemy()
                        create_enemy = True
                        
                        print(f"Enemy created: {enemy.type} | Enemy health: {enemy.health} | Enemies defeated: {Stats.enemies_defeated}")
                        break

    elif user == str(4):
        if not create_character:
            print('You must create a character to perform actions')
            continue

        if not create_enemy:
            print('You must create an enemy to perform actions')
            continue



        options = ['1', '2', '3', '4']
        pick_action = input('1. SHOW STATS\n2. ATTACK\n3. UPGRADE\n4. CHALLENGE\n')
        if not pick_action in options:
             print('Pick one of the given actions')
             continue

        elif pick_action == str(1):
             print(character.show_stats())

        elif pick_action == str(2):
             print(character.attack(enemy))

        elif pick_action == str(3):
             print(character.upgrade())

        else:
            

            make_stronger = input('Make a stronger enemy?\n').lower().strip()
            if make_stronger != 'yes':
                print('Challenge denied')
                continue

            if enemy.health > 0:
                print("You must defeat the current enemy first!")
                continue

            print('Challenge accepted')
            enemy = enemy.make_new()
