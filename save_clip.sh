#!/bin/bash
export LD_LIBRARY_PATH=/usr/local/lib:$LD_LIBRARY_PATH

DEST_DIR="/home/radxa/video_storage"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
TEMP_TS="/tmp/hindsight_temp.ts"
FINAL_MP4="$DEST_DIR/hindsight_$TIMESTAMP.mp4"

mkdir -p "$DEST_DIR"

if ls /mnt/ramdisk/*.ts >/dev/null 2>&1; then
    # Merge segments into a temporary TS file
    cat $(ls -tr /mnt/ramdisk/*.ts) > "$TEMP_TS"
    
    # Remux to MP4 (Copying codec, no re-encoding)
    /usr/local/bin/ffmpeg -i "$TEMP_TS" -c copy -movflags +faststart "$FINAL_MP4"
    
    # Cleanup
    rm "$TEMP_TS"
    echo "Saved for Safari: $FINAL_MP4"
else
    echo "ERROR: No segments found."
    exit 1
fi
