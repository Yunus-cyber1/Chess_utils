# Chess_utils
# ♟️ Chess Path Visualizer

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![UI](https://img.shields.io/badge/UI-Colorama-yellow)

A high-performance command-line tool designed to visualize legal chess moves. This project demonstrates clean **Object-Oriented Programming (OOP)**, efficient **string buffering**, and professional terminal styling.

---

## 📖 Description
This application allows users to select a chess piece and a starting position on a virtual board. It then calculates and highlights all possible legal moves, providing a clear visual representation directly in the terminal.

---

## 🏗️ Project Structure
The code is modularized for clarity and maintainability:
* **`main.py`**: The entry point. Manages the user input loop and high-level execution.
* **`models.py`**: The "brain" of the project. Contains classes for different chess pieces with their specific movement logic.
* **`utils.py`**: The "engine". Handles coordinate conversion, input validation, and optimized board rendering with precise alignment.

---

## 🕹️ How to Use

1. **Run the script**:
   ```bash
   python main.py

## 📸 Preview

![Board Preview](preview.png)
