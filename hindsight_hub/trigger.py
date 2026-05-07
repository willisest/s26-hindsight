import os
import time
import sys
import shutil

# Config
RAM_PATH = "/mnt/ramdisk"
STORAGE_PATH = "/home/radxa/video_storage"

def save_clip(seconds):
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    output_file = f"{STORAGE_PATH}/hindsight_{timestamp}.ts"
    
    # Merge all current segments in RAM to one file
    # 'cat' is the fastest way to join .ts files
    cmd = f"cat {RAM_PATH}/*.ts > {output_file}"
    os.system(cmd)
    print(f"Saved to {output_file}")

if __name__ == "__main__":
    save_clip(30)
