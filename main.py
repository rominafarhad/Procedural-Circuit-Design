import drawer
import logic

def run_generator():
    t, screen = drawer.setup_pen()
    
    # Starting coordinates
    drawer.reset_position(t, -400, 0)
    
    # Generate instructions using L-System logic
    # Start with 'A', repeat 3 times
    commands = logic.apply_rules("A", logic.SCHEMATIC_RULES, 3)
    
    print(f"Final Execution String: {commands}")

    for cmd in commands:
        if cmd == "R":
            drawer.draw_resistor(t)
        elif cmd == "C":
            drawer.draw_capacitor(t)
        elif cmd == "L":
            t.forward(30)
        elif cmd == " ":
            continue
            
    print("Process Finished Successfully.")
    screen.exitonclick()

if __name__ == "__main__":
    run_generator()