+++
title = "Multi-Agent Path Finding"
date = "2025-12-14"
stack = ["Python", "JavaScript", "Bash", "pytest"]
paper = "mapf"
+++

- Reduced Conflict-Based Search (CBS) runtime by **66.4%**, from 237.05 to 79.76 seconds, in an eight-thread benchmark with 60 agents on a 10 × 10 graph.
- Parallelized independent A\* searches using free-threaded Python 3.14 to accelerate individual route planning, which accounted for 80–90% of CBS runtime.
- Developed a graph generator for complex test cases, automated solver validation with Bash scripts, and fixed bugs in the path visualizer.
