# NVIDIA-RRT
Aim
To determine if a sampled node connects to the goal region based on a goal radius.
General Objective
To understand Rapidly-Exploring Random Trees (RRT) as a sampling-based motion planning algorithm used to efficiently explore configuration spaces and find feasible paths.
Specific Objective
To verify whether a sampled node lies within the goal radius:
Goal Radius = 0.4 m
If the node distance ≤ goal radius → Goal Connected
Dataset
OMPL Benchmarks
Source: Open Motion Planning Library
Procedure
Input goal radius
Input sampled node distance from goal
Compare distance with goal radius
If distance ≤ radius → Connect to goal
Display result
Algorithm
Start
Input node distance
Set goal radius
If distance ≤ radius → Goal Connected
Else → Not Connected
Display result
Stop
Code Logic
if distance <= goal_radius:
    result = "Goal Connected"
Result
Since the sampled node distance is within the goal radius:
Goal Connected
Industry Application
RRT is widely used in:
Robotics motion planning
Autonomous vehicles
Drone navigation
Manipulator path planning
Companies like NVIDIA use such algorithms in:
Robotics simulation
Autonomous driving
AI-based navigation systems
Conclusion
RRT efficiently explores large spaces, and goal-region checking is a critical step to determine successful path completion.
