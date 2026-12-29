+++
title = "LQR Controller for TurtleBot3"
date = "2026-04-23"
stack = ["C++", "ROS 2 Humble", "Nav2", "Gazebo", "Python", "rosbag2"]
github = "https://github.com/TommyOh0428/LQR-Controller"
paper = "lqr-controller"
+++

- Co-developed a C++ Nav2 plugin that uses a Linear Quadratic Regulator (LQR) to steer a simulated TurtleBot3 along planned paths at 20 Hz.
- Benchmarked LQR against DWB and MPPI across 18 Gazebo runs using the NavFn and Smac 2D planners. Analyzed ROS 2 recordings in Python to measure tracking error, command smoothness, and time to goal.
- Reached the goal in all six LQR trials with a mean cross-track error of **5.1 cm with NavFn** and **5.4 cm with Smac 2D**.
