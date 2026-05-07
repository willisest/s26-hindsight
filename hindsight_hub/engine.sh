#!/bin/bash

# Ensure the system sees your custom FFmpeg libraries
export LD_LIBRARY_PATH=/usr/local/lib:$LD_LIBRARY_PATH

DEVICE="/dev/video0"

echo "Waiting for $DEVICE..."
while [ ! -e $DEVICE ]; do
    sleep 2
done

# Force hardware to 1080p MJPG
v4l2-ctl --device=$DEVICE --set-fmt-video=width=1920,height=1080,pixelformat=MJPG
# Set to 30fps to help the capture card stay in sync with the VPU
v4l2-ctl --device=$DEVICE --set-parm=30

echo "Encoding 1080p via Rockchip VPU (Circular Buffer)..."

ffmpeg -init_hw_device rkmpp=hw -filter_hw_device hw -y \
-f v4l2 -input_format mjpeg -video_size 1920x1080 -i /dev/video0 \
-vf "format=nv12,hwupload" \
-c:v h264_rkmpp -b:v 4M -g 30 -fps_mode passthrough \
-f segment -segment_time 2 -segment_wrap 30 -reset_timestamps 1 \
/mnt/ramdisk/buffer_%03d.ts


