# L-System Circuit Generator

This is a Python project that uses L-System algorithms to generate electrical circuit schematics. The goal of this tool is to create complex, branching circuit topologies automatically instead of drawing them by hand.

## How it Works
The program uses a set of recursive rules to expand a basic string into a long sequence of drawing commands. It uses a Stack-based system to handle branching, allowing the circuit to grow like a tree while maintaining correct electrical nodes.

## Features
- Procedural generation of resistors, capacitors, inductors, and power sources.
- 90-degree orthogonal layout for a cleaner, industrial look.
- Automatic component labeling (R1, C1, etc.) for easier tracking.
- Vector output support (.ps format).

## Requirements
- Python 3.x
- Turtle graphics library (built-in with Python)

## Usage
Simply run the main script:
python main.py

The labels are rendered using the Consolas font for better technical readability.