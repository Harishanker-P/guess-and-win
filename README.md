# 🎯 Guess & Win Chocolate Game

An interactive number guessing game built with Python and Tkinter, featuring stunning animations, shooting stars, and particle effects. Perfect for exhibitions and events!


## 🎮 Features

- **Beautiful Animations**: Shooting stars, particle explosions, and victory fireworks
- **Interactive Gameplay**: Guess a number between 1-100 in 3 tries
- **Heat Meter System**: Get feedback on how close you are (🔥 Burning Hot to ❄️ Cold)
- **Auto-Reset**: Automatically resets for the next player after each game
- **Responsive Design**: Adapts to any screen size
- **Sound Effects**: Immersive audio feedback for wins, losses, and guesses
- **Prize Integration**: Built-in chocolate prize messaging for winners!

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- tkinter (usually comes with Python)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Harishanker-P/guess-and-win.git
cd guess-and-win
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Add sound files** (optional but recommended)

Create an `assets` folder and add these sound files:
- `start.wav` - Game start sound
- `wrong.wav` - Wrong guess sound
- `error.wav` - Invalid input sound
- `victory.wav` - Win celebration sound
- `gameover.wav` - Game over sound

You can download free sound effects from:
- [Freesound.org](https://freesound.org)
- [Mixkit.co](https://mixkit.co/free-sound-effects/game/)
- [Pixabay Sounds](https://pixabay.com/sound-effects/)

4. **Run the game**
```bash
python game.py
```

## 🎯 How to Play

1. A secret number between 1-100 is generated
2. You have **3 tries** to guess it
3. After each guess, you'll get feedback:
   - 🔥🔥🔥 **BURNING HOT** - Within 5 numbers
   - ♨️♨️ **VERY WARM** - Within 10 numbers
   - 🌡️ **Getting Warmer** - Within 20 numbers
   - ⬆️ **TOO LOW** or ⬇️ **TOO HIGH** - Direction hints
4. **Win** = Get your chocolate! 🍫
5. Game auto-resets for the next player

## 🎮 Controls

- **Type** your guess (1-100)
- **ENTER** - Submit guess
- **ESC** - Exit game

## 📁 Project Structure

```
guess-and-win/
├── game.py              # Main game file
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── assets/             # Sound files (optional)
│   ├── start.wav
│   ├── wrong.wav
│   ├── error.wav
│   ├── victory.wav
│   └── gameover.wav
└── screenshot.png      # Game screenshot (optional)
```

## 🎪 Exhibition Setup

This game is designed for walk-in exhibitions where players come and go:

1. **Start the game** on your exhibition computer
2. **Position it** at eye level for easy visibility
3. **Keep chocolates nearby** for winners! 🍫
4. **Let it run** - the game auto-resets after each round
5. **Monitor occasionally** - press ESC if you need to close

### Tips for Exhibitions:
- Set volume to 50-60% (not too loud)
- Use a large monitor or projector
- Place instruction signs nearby
- Have ~50-100 chocolates ready
- Engage with players and celebrate wins!

## 🛠️ Customization

### Change Difficulty
```python
# In game.py, line 8-10
SECRET_NUMBER = random.randint(1, 150)  # Harder (1-150)
MAX_TRIES = 5  # More tries
```

### Adjust Timing
```python
# Victory celebration time (line ~240)
window.after(6000, reset_game)  # Change 6000 to adjust seconds

# Game over time (line ~270)
window.after(4500, reset_game)  # Change 4500 to adjust seconds
```

### Disable Sounds
Simply don't add the `assets` folder - the game works perfectly without sounds!

## 🎨 Features Breakdown

- **Shooting Stars**: Animated background with colorful trails
- **Particle System**: Explosions on wrong guesses and massive fireworks on wins
- **Responsive Text**: All text scales based on your screen size
- **Heart System**: Visual lives counter (❤️ ❤️ ❤️)
- **Color Feedback**: Different colors for different game states
- **Auto-Reset**: No manual intervention needed between players

## 🐛 Troubleshooting

**Sound not playing?**
- Check that `.wav` files are in the `assets` folder
- Make sure `playsound` is installed
- Game works fine without sounds if needed

**Text too small/large?**
- The game auto-scales to your screen
- Try on the actual exhibition screen for best results

**ESC not working?**
- Close window manually or use Alt+F4 (Windows) / Cmd+Q (Mac)

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 👨‍💻 Author

**Harishanker P**
- GitHub: [@Harishanker-P](https://github.com/harishanker-p)

## 🎉 Acknowledgments

- Built with Python and Tkinter
- Designed for interactive exhibitions
- Sound effects from Freesound.org (if applicable)

---

**Enjoy the game! 🍫🎯**

For questions or issues, please open an issue on GitHub.
