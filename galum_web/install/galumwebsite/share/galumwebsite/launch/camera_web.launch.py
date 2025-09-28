# camera_web.launch.py
from pathlib import Path
from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node

def generate_launch_description():
    home = str(Path.home())
    hls_dir = f"{home}/hls"
    hls_out = f"{hls_dir}/stream.m3u8"

    return LaunchDescription([
        # 0) Ensure output dir exists
        ExecuteProcess(
            cmd=['bash','-lc', f'mkdir -p "{hls_dir}"'],
            output='screen'
        ),

        # 1) rosbridge websocket
        Node(
            package='rosbridge_server',
            executable='rosbridge_websocket',
            name='rosbridge_websocket',
            output='screen',
            parameters=[{'port': 9090}],
        ),

        # 2) ffmpeg: USB camera -> HLS files (software x264 on laptop)
        ExecuteProcess(
            cmd=[
                'ffmpeg',
                '-f', 'v4l2',
                '-input_format', 'mjpeg',
                '-framerate', '30',
                '-video_size', '1280x720',
                '-i', '/dev/video0',
                # colors/pixel format + scaling
                '-vf', 'scale=1280:720,format=yuv420p',
                # use software encoder on laptop
                '-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'zerolatency',
                '-b:v', '2500k',
                '-g', '30', '-sc_threshold', '0',
                '-force_key_frames', 'expr:gte(t,n_forced*1)',
                '-an',
                '-f', 'hls',
                '-hls_time', '1',
                '-hls_list_size', '6',
                '-hls_flags', 'delete_segments+append_list+independent_segments',
                hls_out
            ],
            output='screen'
        ),

        # 3) static web server on the HLS directory
        ExecuteProcess(
            cmd=['python3', '-m', 'http.server', '8000', '--directory', hls_dir],
            output='screen'
        ),
    ])
