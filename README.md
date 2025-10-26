# Game Clicker Automation

Python script to automate game actions.

## Setup

1. Virtual environment is already created
2. Activate it and install dependencies:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

### Step 1: Discover Click Position
Run the script in discovery mode to find the exact coordinates where you want to click:

```bash
python automato.py --discover
```

Move your mouse to the desired position in your game and press `SPACE` to capture the coordinates (or press `ESC` to quit).
Those coordinates are the fish coordinates in your inventory. Remember that your inventory have to be open all the time so we can keep filling the pile of fishes.

### Step 2: Update Coordinates
Edit `automato.py` and update these lines with your captured coordinates:
```python
TARGET_X = 500  # Your X coordinate
TARGET_Y = 300  # Your Y coordinate
```

### Step 3: Run Automation
```bash
python automato.py
```

The script will loop continuously until you press **'Q'** to stop it.

For testing with just one cycle:
```bash
python automato.py --test
```

## What it does:
1. Waits 2.5 seconds initially
2. Presses keyboard button '2' repeatedly (8 times total)
3. On the 8th press, performs a RIGHT-CLICK at the specified position
4. Continues pressing '2' a few more times after clicking

## Safety Features
- **Failsafe**: Move your mouse to any corner of the screen to abort the script
- **3-second delay**: Gives you time to switch to the game window

## Customization
Edit these variables in `automato.py`:
- `TARGET_X`, `TARGET_Y`: Right-click coordinates
- `INITIAL_WAIT`: Seconds to wait before starting (default: 2.5)
- `PRESS_COUNT`: Number of times to press '2' before clicking (default: 8)
- `PRESS_INTERVAL`: Time between key presses in seconds (default: 0.3)
