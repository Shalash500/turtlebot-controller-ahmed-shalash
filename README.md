# TurtleBot Controller

A simple ROS 2 Jazzy package that demonstrates publisher and subscriber communication using the `/cmd_vel` topic.

The project contains:

- **Publisher Node** (`turtlebot_controller.py`)
  - Reads keyboard input.
  - Publishes `Twist` messages to `/cmd_vel`.
  - Controls TurtleBot movement.

- **Subscriber Node** (`turtlebot_monitor.py`)
  - Subscribes to `/cmd_vel`.
  - Receives the published `Twist` messages.
  - Prints the received linear and angular velocities.

---

# Project Structure

```
turtlebot-controller-ahmed-shalash/
│
├── turtlebot_controller/
│   ├── turtlebot_controller.py
│   ├── turtlebot_monitor.py
│   └── __init__.py
│
├── demo/
│   └── turtlebot_demo.webm
│
├── package.xml
├── setup.py
├── setup.cfg
├── resource/
├── test/
└── README.md
```

---

# Step 1 — Create the Workspace

Create a ROS 2 workspace.

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
```

Clone the repository.

```bash
git clone https://github.com/Shalash500/turtlebot-controller-ahmed-shalash.git
```

Go back to the workspace.

```bash
cd ~/ros2_ws
```

---

# Step 2 — Build the Package

Build the package using **colcon**.

```bash
colcon build
```

Source the workspace.

```bash
source install/setup.bash
```

---

# Step 3 — Run the Monitor Node

Open a new terminal.

Source the workspace.

```bash
source ~/ros2_ws/install/setup.bash
```

Run the subscriber.

```bash
ros2 run turtlebot_controller turtlebot_monitor
```

The monitor waits for incoming `Twist` messages on `/cmd_vel`.

---

# Step 4 — Run the Controller Node

Open another terminal.

Source the workspace.

```bash
source ~/ros2_ws/install/setup.bash
```

Run the controller.

```bash
ros2 run turtlebot_controller turtlebot_controller
```

---

# Keyboard Controls

| Key | Action |
|------|--------|
| **W** | Move Forward |
| **S** | Move Backward |
| **A** | Turn Left |
| **D** | Turn Right |
| **Q** | Stop Robot and Exit |

Any other key sends zero velocity to stop the robot.

---

# ROS 2 Commands Used

## Build the package

```bash
colcon build
```

Builds every package inside the workspace.

---

## Source the workspace

```bash
source install/setup.bash
```

Makes ROS 2 recognize the newly built package.

---

## Run the controller node

```bash
ros2 run turtlebot_controller turtlebot_controller
```

Starts the publisher node that reads keyboard input and publishes `Twist` messages.

---

## Run the monitor node

```bash
ros2 run turtlebot_controller turtlebot_monitor
```

Starts the subscriber node that listens to `/cmd_vel` and displays received messages.

---

# How the Nodes Work

## Publisher Node (`turtlebot_controller.py`)

This node:

- Creates a publisher on `/cmd_vel`
- Reads keyboard input without pressing Enter
- Creates `Twist` messages
- Assigns:
  - `linear.x` for forward/backward movement
  - `angular.z` for turning
- Publishes the message to `/cmd_vel`
- Stops the robot when **Q** is pressed

---

## Subscriber Node (`turtlebot_monitor.py`)

This node:

- Subscribes to `/cmd_vel`
- Receives `Twist` messages
- Reads:
  - `linear.x`
  - `angular.z`
- Prints the received values in the terminal

---

# ROS 2 Communication

Publisher

```
Keyboard
      │
      ▼
turtlebot_controller
      │
Publishes Twist
      │
      ▼
    /cmd_vel
      │
      ▼
turtlebot_monitor
      │
Prints received values
```

---

# Demo

A demonstration video is included in the repository.

Location:

```
demo/turtlebot_demo.webm
```

The video shows:

- Running the publisher node
- Running the subscriber node
- TurtleBot moving
- Subscriber receiving and printing velocity commands

---

# Expected Output

Controller terminal:

```
TurtleBot Controller Started.
Use W/A/S/D to move, Q to quit.
```

Monitor terminal:

```
Robot Command Received -> Linear: 0.10, Angular: 0.00

Robot Command Received -> Linear: 0.0, Angular: 0.50

RRobot Command Received -> Linear: -0.10, Angular: 0.00
```

---

# Author

Ahmed Shalash