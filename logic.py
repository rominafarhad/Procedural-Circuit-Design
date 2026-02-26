def apply_rules(axiom, rules, depth):
    result = axiom
    for _ in range(depth):
        new_string = ""
        for char in result:
            if char in rules:
                new_string += rules[char]
            else:
                new_string += char
        result = new_string
    return result

# R: Resistor, C: Capacitor, L: Line (Wire), +: Move Up, -: Move Down
SCHEMATIC_RULES = {
    "A": "R L B",
    "B": "C L A"
}