import drawer
import logic

def run_generator():
    # 1. Initialize graphics
    t, screen = drawer.setup_pen()
    
    # Change speed to see the drawing process (1 = slow, 10 = fast, 0 = instant)
    t.speed(3) 
    
    # 2. Set starting position
    drawer.reset_position(t, -420, 0)
    
    # 3. Generate schematic instructions (Depth 3)
    raw_commands = logic.apply_rules("A", logic.SCHEMATIC_RULES, 3)
    
    print("--- Generator Engine Started ---")
    print(f"Sequence: {raw_commands}")

    # 4. Interpret and Draw
    for cmd in raw_commands:
        if cmd == "R":
            drawer.draw_resistor(t)
        elif cmd == "C":
            drawer.draw_capacitor(t)
        elif cmd == "L":
            t.forward(30)
            
    print("--- Rendering Complete ---")
    
    # 5. Export result
    drawer.save_output(screen, "schematic_output")
    
    print("Drawing finished. Click on the window to close it.")
    screen.mainloop() # This keeps the window open until you close it

if __name__ == "__main__":
    run_generator()