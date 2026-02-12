import time
import sys
import os

def clear_screen():

    os.system('cls' if os.name == 'nt' else 'clear')

def countdown(seconds):

    print(f"Get ready! Starting in...")
    for i in range(seconds, 0, -1):
        print(f"{i}...")
        time.sleep(1)
        sys.stdout.flush()
    clear_screen()

def print_lyrics(lyrics, delay_multiplier=1.0):

    lines = lyrics.strip().split('\n')
    
    for line in lines:
        line = line.strip()
        

        if not line:
            print("") 
            time.sleep(1.0 * delay_multiplier)
            continue
            

        print(line)
        sys.stdout.flush()
        
        delay = 1.0 + (len(line) * 0.08) 
        

        final_delay = delay * delay_multiplier
        

        time.sleep(final_delay)

def main():

    song_lyrics = """
   The lights go out and I can't be saved
Tides that I tried to swim against
Have brought me down upon my knees
Oh, I beg, I beg and plead
Singin' come out of things un said
Shoot an apple off my head
And a trouble that can't be named
A tiger's waiting to be tamed, singin'
    """


    try:
        clear_screen()
        print("--- TERMINAL KARAOKE ---")
        print("1. Start Singing")
        print("2. Adjust Speed (Default: 1.0)")
        
        try:
            choice = input("Enter choice (1 or 2): ").strip()
        except EOFError:
             choice = '1'

        speed = 1.0
        if choice == '2':
            try:
                user_speed = input("Enter delay multiplier (e.g., 0.8 for faster, 1.2 for slower): ")
                speed = float(user_speed)
                print(f"Speed set to {speed}x")
                time.sleep(1)
            except ValueError:
                print("Invalid input. Using default speed (1.0).")
                time.sleep(1)
        
        countdown(3)
        print_lyrics(song_lyrics, speed)
        
        print("\n--- End of Song ---")
        input("Press Enter to exit...")
        
    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit(0)

if __name__ == "__main__":
    main()
