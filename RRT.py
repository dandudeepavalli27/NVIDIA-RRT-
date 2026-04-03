# SESSION 17 – RRT (Goal Connection Check)

# Step 1: Input values
goal_radius = 0.4   # in meters
distance = 0.3      # example sampled node distance

# Step 2: Check connection
if distance <= goal_radius:
    print("Goal Connected")
else:
    print("Goal Not Connected")

print("\nProgram Executed Successfully")
