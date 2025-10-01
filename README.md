# AI_Connect_four_Player 🎮

![Screenshot](https://github.com/nimasayad37/AI_Connect_four_Player/blob/main/image.png?raw=true)  <!-- optional -->

## 📝 Description
This project implements the game **Connect Four** with multiple AI algorithms.  
Players can compete against AI or against another human.  

Implemented AI algorithms:
- **Minimax**
- **Alpha-Beta Pruning**
- **Expectimax**

You can also set the **depth** for each AI to control difficulty.

---

## 🚀 Features
- Human vs Human gameplay  
- Human vs AI gameplay  
- AI vs AI gameplay with adjustable depth  
- Visualization of the game board  

---
- Files:
  - engine.py: The algorithms minimax, alpha-beta-pruning and expectimax are implemented in this file.
  - game.py: The logic and rules of the game are implemented in this file.
  - gui.py: Includes the graphic render of the game.
  - utils.py: Includes the function 'evaluate_board' that the algorithms use to evaluate the board in real time and in different depths in order decide their next move.
  - main.py: The main file.
  - gozaresh_ai_3.pdf: An essay on the project as a whole and the results reached during it.

---

## 🛠️ Tech Stack
- Python 3.12  
- Libraries: `numpy`, `pygame`  

---

## 📦 Installation
```bash
git clone https://github.com/yourusername/connect-four-ai.git
pip install -r requirements.txt
