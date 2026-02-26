import drawer
import logic

def run_generator():
    # 1. Initialize graphics
    t, screen = drawer.setup_pen()
    
    # 2. Set starting position
    drawer.reset_position(t, -420, 0)
    
    # 3. Generate schematic instructions (Depth 3 for complexity)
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
        elif cmd == " ":
            continue
            
    print("--- Rendering Complete ---")
    
    # 5. Export result
    drawer.save_output(screen, "schematic_output")
    
    print("Click on window to close.")
    screen.exitonclick()

if __name__ == "__main__":
    run_generator()