#!/bin/bash
# Start the video engine in the background
bash /home/radxa/hindsight_hub/engine.sh &

# Start the button listener in the foreground
/usr/bin/python3 /home/radxa/hindsight_hub/listener.py
