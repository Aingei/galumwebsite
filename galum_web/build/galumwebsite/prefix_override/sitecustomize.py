import sys
if sys.prefix == '/home/aingei/galum_ws/galum_venv':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/aingei/galumwebsite/galum_web/install/galumwebsite'
