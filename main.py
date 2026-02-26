from drawer import CircuitDrawer
import logic

def run_ultra_generator():
    # Initialize the Pro Drawer Class
    cd = CircuitDrawer()
    
    # Starting Position: Bottom Center
    cd.t.penup()
    cd.t.goto(0, -380)
    cd.t.setheading(90)
    cd.t.pendown()
    
    # Generate Instructions - Depth 3 is massive!
    commands = logic.apply_rules("A", logic.SCHEMATIC_RULES, 3)
    stack = []

    print("--- [ULTRA GENERATOR ACTIVE] ---")
    print(f"Total instructions to process: {len(commands)}")

    for cmd in commands:
        if cmd == "R": cd.draw_resistor()
        elif cmd == "C": cd.draw_capacitor()
        elif cmd == "I": cd.draw_inductor()
        elif cmd == "S": cd.draw_source()
        elif cmd == "L": cd.t.forward(30)
        elif cmd == "+": cd.t.right(45) # Professional 45-degree branching
        elif cmd == "-": cd.t.left(45)
        elif cmd == "[": # Save current state (Position & Heading)
            stack.append((cd.t.position(), cd.t.heading()))
        elif cmd == "]": # Backtrack to last node
            if stack:
                pos, head = stack.pop()
                cd.t.penup()
                cd.t.setposition(pos)
                cd.t.setheading(head)
                cd.t.pendown()

    # Print Topology Statistics
    print("\n--- [NETWORK TOPOLOGY REPORT] ---")
    total_comps = sum(cd.counters.values())
    print(f"Total Components Mapped: {total_comps}")
    for key, value in cd.counters.items():
        print(f" - {key} Elements: {value}")

    # Finalize and Save
    cd.save_output("ultra_dense_network")
    print("\nProcess finished. Close the window to exit.")
    cd.screen.mainloop()

if __name__ == "__main__":
    run_ultra_generator()