# ROS2 Navigation Stack – Manual Bringup Guide

## Overview

This project implements a **ROS2 Navigation2 (Nav2) pipeline** for a mobile robot simulated in Gazebo.
The robot performs:

* Map loading
* Localization using **AMCL**
* Global path planning
* Local trajectory control
* Autonomous navigation through RViz.

The navigation system is launched **manually in modular steps** to clearly demonstrate each component of the Nav2 architecture.

---

# System Architecture

```
Gazebo Simulation
        │
        ▼
Robot Sensors (LiDAR / IMU)
        │
        ▼
Map Server
        │
        ▼
AMCL Localization
        │
        ▼
Navigation Stack (Nav2)
 ├── Planner Server
 ├── Controller Server
 ├── Behavior Server
 └── BT Navigator
        │
        ▼
Velocity Commands (/cmd_vel)
        │
        ▼
Robot Motion
```

---

# Required Parameter Files

The project includes parameter files for the navigation components:

```
testbed_navigation/config/
    nav2_params.yaml      -> navigation parameters
testbed_bringup/maps/
    testbed_world.yaml    -> map configuration
    testbed_world.pgm     -> occupancy grid map
```

---

# Launch Files

The system uses modular launch files:

| Launch File                      | Purpose                                        |
| -------------------------------- | ---------------------------------------------- |
| `testbed_full_bringup.launch.py` | Starts Gazebo simulation and robot             |
| `amcl_navigation.launch.py`      | Starts localization                            |
| `map_loader.launch.py`           | Loads the static map                           |
| `navigation.launch.py`           | Starts Nav2 planner, controller, and navigator |

---

# Running the System

This setup uses **multiple terminals** to manually start each navigation component.

Before running any command in a new terminal, run:

```
source /opt/ros/humble/setup.bash
source ~/assignment_ws/install/setup.bash
```

---

# Terminal 1 – Launch Robot Simulation

```
ros2 launch testbed_bringup testbed_full_bringup.launch.py
```

This launches:

* Gazebo simulation
* Robot model
* Robot sensors
* RViz visualization

You should see:

* Gazebo world
* Robot spawned in the environment
* RViz window opening


# Terminal 2 – Launch AMCL Navigation

```
ros2 launch testbed_navigation amcl_navigation.launch.py
```

This starts:

* AMCL localization node
* Laser scan subscription
* Particle filter initialization

---

# RViz Configuration

Inside RViz:

1. Set **Fixed Frame = map**
2. Add **Map** display
3. Add **LaserScan**
4. Add **TF**

If the map does not appear yet, continue to the next step.

---

# Terminal 3 – Load the Map

```
ros2 launch testbed_navigation map_loader.launch.py
```

This loads the occupancy grid map using the map server.

### Verify map topic

Run:

```
ros2 topic list | grep map
```

Expected topics:

```
/map
/map_updates
```

If the map still does not appear in RViz:

Repeat **Terminal 3**.

---

# Terminal 4 – Configure and Activate Map Server & AMCL
```
ros2 lifecycle set /map_server configure
ros2 lifecycle set /map_server activate

ros2 lifecycle set /amcl configure
ros2 lifecycle set /amcl activate
```

These commands transition the lifecycle nodes from **inactive → active state**.

If lifecycle transition fails:

Check available transitions:

```
ros2 lifecycle get /map_server
```

---

# Initialize Robot Pose in RViz

1. Click **2D Pose Estimate**
2. Click the robot's location on the map
3. Drag the arrow to match robot orientation

This step allows **AMCL to estimate the robot pose**.

---

# Terminal 5 – Launch Navigation Stack

```
ros2 launch testbed_navigation navigation.launch.py
```

This launches the main navigation nodes:

* Planner Server
* Controller Server
* BT Navigator

---

# Terminal 6 – Activate Planner, Controller, and Navigator

```
ros2 lifecycle set /planner_server configure
ros2 lifecycle set /planner_server activate

ros2 lifecycle set /controller_server configure
ros2 lifecycle set /controller_server activate

ros2 lifecycle set /bt_navigator configure
ros2 lifecycle set /bt_navigator activate
```

These nodes are responsible for:

* global path planning
* trajectory generation
* navigation behavior execution

---

# Terminal 7 – Start Behavior Server

```
ros2 run nav2_behaviors behavior_server
```

The behavior server handles recovery behaviors such as:

* spin
* backup
* wait

These behaviors help the robot recover when navigation fails.

---

# Terminal 8 – Activate Behavior Server

```
ros2 lifecycle set /behavior_server configure
ros2 lifecycle set /behavior_server activate
```

This activates recovery behaviors in the navigation stack.

---

# Sending Navigation Goals

After all nodes are active:

1. Click **2D Goal Pose** in RViz
2. Select a destination on the map

The robot will:

1. Generate a global path
2. Compute local trajectories
3. Navigate to the goal while avoiding obstacles

---

# Common Issues and Troubleshooting

### Map not appearing in RViz

Possible causes:

* map_server not activated
* map topic not published

Fix:

```
ros2 lifecycle set /map_server activate
```

or redo **Terminal 3**.

---

### Robot not moving after goal

Check velocity commands:

```
ros2 topic echo /cmd_vel
```

If no messages appear:

Planner or controller nodes are not active.

Redo **Terminal 6**.

---

### AMCL cannot localize robot

Make sure:

* **2D Pose Estimate** is set
* Laser scan topic `/scan` is active

Check:

```
ros2 topic echo /scan
```

---

# Demonstration

Screenshots and demonstration video are provided showing:

* Map loading
* AMCL localization
* Robot navigation

 
## Contact Info 
 - Name: Vaishali Patel
 - Contact number: 8837051581
 - Email Address: vaishali8602@gmail.com
