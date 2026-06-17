import time
import threading
import random
import os

# Global poll data
poll_options = {
    "A": {"name": "Python", "votes": 0},
    "B": {"name": "Java", "votes": 0},
    "C": {"name": "C++", "votes": 0},
    "D": {"name": "JavaScript", "votes": 0}
}

lock = threading.Lock()
polling_active = True

def clear_screen():
    """Clears the terminal screen for a clean, real-time UI refresh."""
    os.system('cls' if os.name == 'nt' else 'clear')

def display_results():
    """Renders the current live polling dashboard."""
    clear_screen()
    print("=============================================")
    print("       📊 LIVE POLL: FAVORITE LANGUAGE       ")
    print("=============================================")
    print("Options:")
    for key, data in poll_options.items():
        print(f"  [{key}] {data['name']}")
    print("---------------------------------------------")
    
    with lock:
        total_votes = sum(opt["votes"] for opt in poll_options.values())
        
        print("Live Results:")
        for key, data in poll_options.items():
            count = data["votes"]
            # Calculate percentage safely
            pct = (count / total_votes * 100) if total_votes > 0 else 0
            # Create a simple visual progress bar
            bar = "█" * int(pct // 5)
            print(f"  {data['name']:<12} : {bar:<20} {count} vote(s) ({pct:.1f}%)")
            
    print("---------------------------------------------")
    print(f"Total Votes Cast: {total_votes}")
    print("=============================================")

def simulate_background_voters():
    """Simulates other users casting votes asynchronously in the background."""
    global polling_active
    while polling_active:
        # Sleep for a random interval between 1 to 3 seconds to mimic real users
        time.sleep(random.uniform(1.0, 3.0))
        
        with lock:
            if not polling_active:
                break
            # Pick a random option and increment its vote count
            random_choice = random.choice(["A", "B", "C", "D"])
            poll_options[random_choice]["votes"] += 1
            
        # Refresh the screen with updated numbers
        display_results()
        print("\nPress Enter to cast your own vote...")

def main():
    global polling_active
    
    # Initialize the background simulation thread
    sim_thread = threading.Thread(target=simulate_background_voters, daemon=True)
    sim_thread.start()
    
    # Initial display render
    display_results()
    
    try:
        while True:
            input("\nPress Enter to cast your own vote...")
            
            # Briefly pause background printing to take clean user input
            print("\n--- YOUR VOTE ---")
            choice = input("Enter your choice (A/B/C/D) or 'Q' to quit: ").strip().upper()
            
            if choice == 'Q':
                print("Exiting Poll application.")
                break
                
            if choice in poll_options:
                with lock:
                    poll_options[choice]["votes"] += 1
                print(f"✅ Your vote for {poll_options[choice]['name']} has been counted!")
                time.sleep(1) # Let the user see confirmation
            else:
                print("❌ Invalid option selected.")
                time.sleep(1)
            
            # Refresh dashboard after user interaction
            display_results()
            
    except KeyboardInterrupt:
        print("\nPoll closed.")
    finally:
        polling_active = False

if __name__ == "__main__":
    main()