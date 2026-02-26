def apply_rules(axiom, rules, depth):
    result = axiom
    for _ in range(depth):
        new_string = ""
        for char in result:
            new_string += rules.get(char, char)
        result = new_string
    return result

# Advanced Recursive Grammar for Power Grid Simulation
# Each 'A' expands into a complex network of branching paths
SCHEMATIC_RULES = {
    "A": "L R [ + L C A ] [ - L I A ] L S [ + L R ] [ - L C ] L A",
    "B": "L I [ + L S ] [ - L R ] L C"
}