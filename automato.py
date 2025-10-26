#!/usr/bin/env python3
"""
Game automation script
Presses keyboard button '2' repeatedly, counts to 8 presses,
then right-clicks at a specific position.
"""

import pyautogui
import time
import sys

# Configuration
TARGET_X = 1754  # Change this to your target X coordinate
TARGET_Y = 555  # Change this to your target Y coordinate
INITIAL_WAIT = 3  # Seconds to wait before starting (2-3 seconds)
PRESS_COUNT = 8  # Number of times to press '2' before clicking
PRESS_INTERVAL = 1.5  # Time between key presses in seconds
MAX_FISH = 338  # Stop automatically when reaching this many fish
FISH_PER_CYCLE = 8  # How many fish caught per cycle (adjust if needed)

# Eating configuration (every 30 minutes)
EAT_INTERVAL = 30 * 60  # 30 minutes in seconds
EAT_POSITION_1_X = 1581  # First click position for eating
EAT_POSITION_1_Y = 535   # First click position for eating
EAT_POSITION_2_X = 786   # Second click position for eating
EAT_POSITION_2_Y = 388   # Second click position for eating
EAT_WAIT = 1  # Seconds to wait between eating clicks
EAT_RESUME_WAIT = 2  # Seconds to wait before resuming fishing


def discover_mouse_position():
    """
    Helper function to discover mouse coordinates.
    Move your mouse to the desired position and press SPACE to capture.
    """
    from pynput import keyboard as kb

    print("Mouse Position Discovery Mode")
    print("Move your mouse to the desired click position")
    print("Press 'SPACE' to capture coordinates or 'ESC' to quit")
    print("-" * 50)

    captured = False
    should_quit = False
    current_x, current_y = 0, 0

    def on_press(key):
        nonlocal captured, should_quit, current_x, current_y
        try:
            if key == kb.Key.space:
                x, y = pyautogui.position()
                current_x, current_y = x, y
                captured = True
                return False  # Stop listener
            elif key == kb.Key.esc:
                should_quit = True
                return False  # Stop listener
        except AttributeError:
            pass

    # Start the keyboard listener
    listener = kb.Listener(on_press=on_press)
    listener.start()

    try:
        while listener.running:
            x, y = pyautogui.position()
            print(f"\rCurrent position: X={x:4d} Y={y:4d}", end="", flush=True)
            time.sleep(0.1)
    finally:
        listener.stop()

    if captured:
        print(f"\n\n✓ Captured position: X={current_x}, Y={current_y}")
        print("\nUpdate your script with:")
        print(f"TARGET_X = {current_x}")
        print(f"TARGET_Y = {current_y}")
        return current_x, current_y
    elif should_quit:
        print("\n\nExiting discovery mode...")
        return None, None


def send_key_applescript(key):
    """Send a keystroke using AppleScript"""
    import subprocess

    script = f'tell application "System Events" to keystroke "{key}"'
    try:
        subprocess.run(["osascript", "-e", script], check=True, capture_output=True)
        return True
    except Exception as e:
        print(f"    Error sending key: {e}")
        return False


def send_right_click_applescript(x, y):
    """Send a right-click using AppleScript"""
    import subprocess

    # AppleScript to right-click at position
    script = f"""
    tell application "System Events"
        set currentPosition to do shell script "echo " & {x} & " " & {y}
        do shell script "cliclick rc:{x},{y}"
    end tell
    """
    try:
        subprocess.run(["osascript", "-e", script], check=True, capture_output=True)
        return True
    except Exception:
        # Fallback to pynput if AppleScript fails
        from pynput.mouse import Button, Controller as MouseController

        mouse = MouseController()
        mouse.position = (x, y)
        time.sleep(0.1)
        mouse.click(Button.right, 1)
        return True


def perform_eating_sequence():
    """Perform the eating sequence (two left clicks)"""
    from pynput.mouse import Button, Controller as MouseController

    mouse = MouseController()
    
    print("\n" + "🍖" * 30)
    print("⏰ TIME TO EAT! (30 minutes passed)")
    print("🍖" * 30)
    
    # First click
    print(f"Step 1: Left-clicking at ({EAT_POSITION_1_X}, {EAT_POSITION_1_Y})...")
    mouse.position = (EAT_POSITION_1_X, EAT_POSITION_1_Y)
    time.sleep(0.2)
    mouse.click(Button.left, 1)
    print("  ✓ First click done")
    
    # Wait
    print(f"Waiting {EAT_WAIT} second(s)...")
    time.sleep(EAT_WAIT)
    
    # Second click
    print(f"Step 2: Left-clicking at ({EAT_POSITION_2_X}, {EAT_POSITION_2_Y})...")
    mouse.position = (EAT_POSITION_2_X, EAT_POSITION_2_Y)
    time.sleep(0.2)
    mouse.click(Button.left, 1)
    print("  ✓ Second click done")
    
    # Wait before resuming fishing
    print(f"Waiting {EAT_RESUME_WAIT} seconds before resuming fishing...")
    time.sleep(EAT_RESUME_WAIT)
    
    print("🍖 Eating complete! Resuming fishing...\n")


def run_automation(test_mode=False, max_fish=None):
    """
    Main automation routine for Albion Online using AppleScript
    Loops continuously until 'Q' is pressed or max fish reached
    Eats every 30 minutes
    """
    from pynput import keyboard as kb
    
    # Use provided max_fish or default from config
    fish_limit = max_fish if max_fish is not None else MAX_FISH

    # Flag to control the loop
    should_stop = False

    def on_press(key):
        nonlocal should_stop
        try:
            if key.char == "q" or key.char == "Q":
                print("\n\n🛑 'Q' pressed - Stopping automation...")
                should_stop = True
                return False  # Stop listener
        except AttributeError:
            # Special key (like esc) pressed
            if key == kb.Key.esc:
                print("\n\n🛑 'ESC' pressed - Stopping automation...")
                should_stop = True
                return False

    print("=" * 60)
    print("IMPORTANT: macOS Accessibility Permissions Required!")
    print("=" * 60)
    print("If this doesn't work, you need to grant permissions:")
    print("1. Open System Settings > Privacy & Security > Accessibility")
    print("2. Add Terminal (or iTerm/your terminal app)")
    print("3. Make sure it's enabled (checkbox checked)")
    print("=" * 60)
    print()

    print("Starting automation in 5 seconds...")
    print("Make sure Albion Online window is focused!")
    if not test_mode:
        print("Press 'Q' at any time to STOP the automation loop")
    time.sleep(5)

    if test_mode:
        print("\n*** TEST MODE: Running just ONE cycle ***\n")
    else:
        print("\n*** CONTINUOUS MODE: Running until you press 'Q' ***\n")

    # Start keyboard listener in a separate thread
    listener = kb.Listener(on_press=on_press)
    listener.start()

    # Initial wait ONLY at the start (not in the loop)
    if not test_mode:
        print(f"Initial wait: {INITIAL_WAIT} seconds to start fishing...")
        time.sleep(INITIAL_WAIT)

    cycle_count = 0
    total_fish = 0
    start_time = time.time()  # Track when we started
    last_eat_time = start_time  # Track last eating time

    try:
        while not should_stop and total_fish < fish_limit:
            # Check if 30 minutes passed since last eating
            current_time = time.time()
            if not test_mode and (current_time - last_eat_time) >= EAT_INTERVAL:
                perform_eating_sequence()
                last_eat_time = current_time
            
            cycle_count += 1
            total_fish += FISH_PER_CYCLE
            
            # Calculate elapsed time
            elapsed_seconds = int(current_time - start_time)
            elapsed_minutes = elapsed_seconds // 60
            
            print(f"\n{'='*60}")
            print(f"CYCLE #{cycle_count} | Fish: {total_fish}/{fish_limit} | Time: {elapsed_minutes}m")
            print(f"{'='*60}")

            if should_stop:
                break

            # Press '2' key repeatedly and count
            press_count = 1 if test_mode else PRESS_COUNT
            print(f"Pressing '2' key {press_count} time(s)...")

            for i in range(1, press_count + 1):
                if should_stop:
                    break

                print(f"  Press #{i}/{press_count} - Pressing '2'...")

                if send_key_applescript("2"):
                    print(f"    ✓ Key '2' sent")
                else:
                    print(f"    ✗ Failed to send key '2'")

                # On the last press, do the right click
                if i == press_count:
                    time.sleep(0.2)
                    print(f"  → Right-clicking at ({TARGET_X}, {TARGET_Y})...")
                    if send_right_click_applescript(TARGET_X, TARGET_Y):
                        print(f"    ✓ Right-click executed")
                    else:
                        print(f"    ✗ Right-click failed")

                time.sleep(PRESS_INTERVAL)

            if should_stop:
                break

            if test_mode:
                print("\n✓ Test cycle completed!")
                break

            # Check if we've reached the fish limit
            if total_fish >= fish_limit:
                print(f"\n🎣 TARGET REACHED! Caught {total_fish} fish!")
                break

            # No extra wait or extra presses - go straight to next cycle
            print(f"✓ Cycle #{cycle_count} done! Total fish: {total_fish}")

    except KeyboardInterrupt:
        print("\n\n🛑 Interrupted by user (Ctrl+C)")
    finally:
        listener.stop()
        
        # Calculate total time
        end_time = time.time()
        total_seconds = int(end_time - start_time)
        total_minutes = total_seconds // 60
        remaining_seconds = total_seconds % 60
        hours = total_minutes // 60
        minutes = total_minutes % 60
        
        # Calculate average time per cycle
        avg_seconds_per_cycle = total_seconds / cycle_count if cycle_count > 0 else 0
        
        print(f"\n{'='*60}")
        print(f"📊 FISHING SESSION SUMMARY")
        print(f"{'='*60}")
        print(f"Cycles completed: {cycle_count}")
        print(f"Total fish caught: {total_fish}/{fish_limit}")
        print(f"Total time: {hours}h {minutes}m {remaining_seconds}s")
        print(f"Average per cycle: {avg_seconds_per_cycle:.1f} seconds")
        if total_fish > 0:
            print(f"Fish per minute: {(total_fish / (total_seconds / 60)):.2f}")
        print(f"{'='*60}")


def main():
    """Main entry point"""
    # Add fail-safe: move mouse to corner to abort
    pyautogui.FAILSAFE = True
    print("=" * 50)
    print("Game Automation Script - Albion Fishing")
    print("=" * 50)
    print("Failsafe enabled: Move mouse to corner to abort")
    print()

    if len(sys.argv) > 1 and sys.argv[1] == "--discover":
        discover_mouse_position()
    elif len(sys.argv) > 1 and sys.argv[1] == "--test":
        print("TEST MODE: Will run just ONE cycle")
        print()
        run_automation(test_mode=True)
    else:
        # Check if fish count provided as parameter
        max_fish = None
        if len(sys.argv) > 1:
            try:
                max_fish = int(sys.argv[1])
                print(f"Target: {max_fish} fish")
            except ValueError:
                print(f"Invalid fish count: {sys.argv[1]}")
                print("Usage: python automato.py [fish_count]")
                print("Example: python automato.py 338")
                return
        else:
            max_fish = MAX_FISH
            print(f"Target: {max_fish} fish (default)")
        
        print(f"Current target coordinates: X={TARGET_X}, Y={TARGET_Y}")
        print("Run with '--discover' flag to find coordinates")
        print("Run with '--test' flag to test with just one cycle")
        print("Press 'Q' at any time to stop")
        print()
        run_automation(max_fish=max_fish)


if __name__ == "__main__":
    main()
