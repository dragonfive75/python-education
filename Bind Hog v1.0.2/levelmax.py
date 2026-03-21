import random
import os

# Initialize game variables
level = 1
player_pos = 5
enemy_pos = random.randint(1, 10)

# Main game loop
while level <= 3:
    os.system('clear' if os.name == 'posix' else 'cls')  # Clear terminal screen
    print(f"Level {level} | Player: {player_pos} | Enemy: {enemy_pos}")  # Display current game state
    
    # Get player input for movement
    move = input("Move (L/R): ").upper()
    player_pos += -1 if move == 'L' else 1  # Update player position based on input
    player_pos = max(1, min(10, player_pos))  # Keep player within bounds (1-10)
    
    # Check if player caught enemy
    if player_pos == enemy_pos:
        print(f"Level {level} Complete!")  # Display level completion message
        level += 1  # Advance to next level
        enemy_pos = random.randint(1, 10)  # Generate new random enemy position
    
# Display game end message
print("Game Won! All levels completed!")