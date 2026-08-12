# ⚔️ Terminal Hero RPG

A lightweight, text-based (CLI) RPG game written in Python that runs directly in your terminal. Create your hero, select a class, battle scaling enemies, collect XP, and level up!

---

## ✨ Features

- **Character Creation:** Custom character name and skill set selection (*Fighter*, *Mage*, *Demon*, *Archer*).
- **Combat System:** Engage in turn-based combat — each attack deals 1 damage and awards 1 XP.
- **Leveling System:** Accumulate XP to upgrade your character and increase your level.
- **Scaling Challenge:** Defeat your current opponent to unlock stronger enemies with higher health pools.
- **Player Stats:** Check your current level, accumulated XP, total defeated enemies, and creation date at any time.

---

## 📋 Game Rules

1. **Experience (XP):** Every successful attack awards **1 XP**.
2. **Defeated Enemies:** Once an enemy reaches `0 HP`, it is defeated. You cannot attack a defeated enemy until you generate a new one.
3. **Scaling Health:** Each newly spawned enemy gains **+2 HP** compared to the base enemy stats.
4. **Upgrades:** The first level upgrade costs **2 XP**. Each subsequent upgrade increases the required XP threshold by 2.

---

## 🛠️ Requirements & Installation

You only need **Python 3.x** installed on your system.

### Running the Game

1. Clone this repository:
   ```bash
   git clone [https://github.com/your-username/cli-python-rpg.git](https://github.com/your-username/cli-python-rpg.git)
