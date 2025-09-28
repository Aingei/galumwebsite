from setuptools import find_packages, setup

package_name = 'galumwebsite'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # 🔧 ติดตั้ง launch file
        ('share/' + package_name + '/launch', ['launch/camera_web.launch.py']),
        # (ถ้ามีไฟล์ HTML/CSS/JS ให้ติดตั้งไปด้วย)
        ('share/' + package_name + '/www', [
            'www/test.html',
            'www/style.css',
            'www/script.js'
        ]),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='aingei',
    maintainer_email='galum@example.com',
    description='Galum Website package',
    license='MIT',
    entry_points={
        'console_scripts': [
            # ถ้าคุณมี Python node เช่น system_stats_node_pi5.py
            # 'system_stats = galumwebsite.system_stats_node_pi5:main',
        ],
    },
)
