# YDLIDAR TG30 ROS2 Integration (Python SDK)

This project demonstrates a robust integration of the **YDLIDAR TG30** with **ROS 2 Humble** using the **YDLIDAR Python SDK**, bypassing the official vendor ROS driver.

## 🚀 Features
- Direct LiDAR data acquisition using YDLIDAR SDK
- Custom ROS2 Python publisher (`/scan`)
- RViz2 visualization
- SLAM Toolbox ready
- Stable and debuggable pipeline

## 🧱 System Architecture

TG30 → Python SDK → ROS2 LaserScan → RViz2 / SLAM


## 🛠 Requirements
- Ubuntu 22.04
- ROS 2 Humble
- YDLIDAR TG30
- Python 3.10+

## 📦 Installation
```bash
sudo apt install ros-humble-rclpy ros-humble-sensor-msgs


▶ Run LiDAR Publisher
ros2 run tg30_lidar tg30_scan

🔁 Static TF
ros2 run tf2_ros static_transform_publisher 0 0 0 0 0 0 base_link laser_frame

🖥 RViz2

Fixed Frame: base_link

Topic: /scan

Style: Points

🧠 Notes

Baudrate must be 512000

Only one process should access /dev/ttyUSB0

📌 Author

Sutariya Vedant Jamanbhai


Save it.

---

# 6️⃣ Check git status

```bash
git status


You should see:

README.md

.gitignore

your Python files

setup.py, package.xml
