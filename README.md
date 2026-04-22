# Voice Dart Counter 🎯

A voice-controlled dart counter web application built with Flask and the Web Speech API.

## Features

- **Voice Input:** Use your voice to enter scores (e.g., "Sixty", "One Hundred Eighty").
- **Game Modes:** Supports 301 and 501.
- **Multiplayer:** Support for 1-8 players with customizable names.
- **Live Statistics:**
  - Average (3-dart average)
  - Personal Highscore
  - Last 5 throws history
- **Checkout Suggestions:** Automatic double-out checkout guide for scores under 171.
- **Responsive Design:** Works on desktop and mobile browsers.

## Requirements

- Python 3.x
- Flask
- A modern browser with Speech Recognition support (Chrome, Edge, Safari)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/martensitta/voice-dart-counter.git
   cd voice-dart-counter
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Access the app:
   Open `http://localhost:8679` in your browser.

## Usage

1. Select the game mode (301 or 501).
2. Set the number of players and their names.
3. Click "Start Game".
4. Click the Microphone icon to start listening.
5. Say the total score of your three darts.
6. The app automatically switches to the next player.

## License

MIT
