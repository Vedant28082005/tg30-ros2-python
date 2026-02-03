from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'tg30_lidar'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        # Required for ament
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),

        # Package manifest
        ('share/' + package_name,
            ['package.xml']),

        # Install launch files
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='robotics-lab',
    maintainer_email='robotics-lab@todo.todo',
    description='YDLIDAR TG30 ROS2 Python driver',
    license='MIT',
    extras_require={
        'test': ['pytest'],
    },
    entry_points={
        'console_scripts': [
            'tg30_scan = tg30_lidar.tg30_scan_publisher:main',
            'fake_odom = tg30_lidar.fake_odom:main',
        ],
    },
)
