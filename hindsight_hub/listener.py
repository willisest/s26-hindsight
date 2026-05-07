import gpiod
import os
import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

CHIP = '/dev/gpiochip3'
LINE_OFFSET = 7

def save_buffer():
    # Use your existing save script or run the cat command
    subprocess.run(["/home/radxa/save_clip.sh"])

class WebTrigger(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/save':
            save_buffer()
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Success: Buffer Saved")

def run_web_server():
    server = HTTPServer(('0.0.0.0', 8080), WebTrigger)
    server.serve_forever()

# 1. Start Web Trigger in background
Thread(target=run_web_server, daemon=True).start()

# 2. Start Physical Button Listener (Main Loop)
with gpiod.request_lines(CHIP, consumer="hindsight",
    config={LINE_OFFSET: gpiod.LineSettings(
        direction=gpiod.Direction.INPUT, 
        edge_detection=gpiod.Edge.FALLING,
        bias=gpiod.Bias.PULL_UP)}) as line:
    
    while True:
        if line.wait_edge_events():
            save_buffer()
