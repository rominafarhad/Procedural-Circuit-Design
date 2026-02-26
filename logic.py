def apply_rules(axiom, rules, depth):
    """
    Recursively applies L-System production rules to an initial axiom.
    Returns a string of commands for the drawer.
    """
    result = axiom
    for _ in range(depth):
        # Generate next generation of the string based on defined rules
        result = "".join(rules.get(c, c) for c in result)
    return result

# Formal Grammar Rules for the Circuit Topology
# A -> Main branch that expands into resistors, capacitors, and sub-branches
SCHEMATIC_RULES = {
    "A": "L R [ + L C A ] [ - L I A ] L S [ + L R ] [ - L C ] L A"
}