from drawer import CircuitDrawer
import logic

def run_optimized_generator():
    """Main execution function to generate the circuit network."""
    cd = CircuitDrawer()
    
    # Initialize position: Start from bottom center growing upwards
    cd.t.color("#7F8C8D")
    cd.t.penup()
    cd.t.goto(0, -350)
    cd.t.setheading(90)
    cd.t.pendown()
    
    # Process L-System rules (Depth 3 provides high complexity without clutter)
    commands = logic.apply_rules("A", logic.SCHEMATIC_RULES, 3)
    
    # Stack to store (position, heading) for branching nodes
    stack = []

    print("--- GENERATING OPTIMIZED INDUSTRIAL NETWORK ---")
    
    for cmd in commands:
        if cmd == "R":
            cd.draw_resistor()
        elif cmd == "C":
            cd.draw_capacitor()
        elif cmd == "I":
            cd.draw_inductor()
        elif cmd == "S":
            cd.draw_source()
        elif cmd == "L":
            cd.t.forward(50) # Extended spacing for visual clarity
        elif cmd == "+":
            cd.t.right(90)   # Orthogonal branching for professional layout
        elif cmd == "-":
            cd.t.left(90)
        elif cmd == "[": 
            # Push current state to stack (Start of a branch)
            stack.append((cd.t.position(), cd.t.heading()))
        elif cmd == "]":
            # Pop state from stack (Return to the branch node)
            if stack:
                p, h = stack.pop()
                cd.t.penup()
                cd.t.setposition(p)
                cd.t.setheading(h)
                cd.t.pendown()

    print(f"Network Complete: {sum(cd.counters.values())} Components labeled and placed.")
    cd.save_output("final_optimized_network")
    cd.screen.mainloop()

if __name__ == "__main__":
    run_optimized_generator()