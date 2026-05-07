import os
import subprocess
from http.server import SimpleHTTPRequestHandler, HTTPServer

# Force the server to look in your storage folder
os.chdir("/home/radxa/video_storage")

class HubHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        # 1. Handle the Save Button click
        if self.path == '/save':
            subprocess.run(["bash", "/home/radxa/save_clip.sh"])
            # Auto-refresh back to the gallery after 2 seconds
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(b"<meta http-equiv='refresh' content='1;url=/'><h1 style='font-family:sans-serif; text-align:center; margin-top:50px;'>Clip Saved! Reloading...</h1>")
            
        # 2. Build the Custom HTML Gallery
        elif self.path == '/':
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            
            html = """
            <html><head><meta name='viewport' content='width=device-width, initial-scale=1'>
            <style>
                body { font-family: sans-serif; padding: 20px; background: #121212; color: #ffffff; }
                .btn { display: block; width: 100%; padding: 20px; background: #ff3333; color: white; text-align: center; text-decoration: none; font-size: 24px; font-weight: bold; border-radius: 10px; margin-bottom: 30px; border: none; box-sizing: border-box; }
                .btn:active { background: #cc0000; }
                a { color: #4da6ff; text-decoration: none; font-size: 18px; display: block; padding: 10px 0; border-bottom: 1px solid #333; }
            </style></head><body>
            <a href='/save' class='btn'>TRIGGER SAVE</a>
            <h2>Hindsight Clips:</h2>
            """
            


            # List only MP4s, newest first
            files = sorted([f for f in os.listdir('.') if f.endswith('.mp4')], reverse=True)
            for f in files:
                # Strip out the extra text for a clean display
                clean_name = f.replace('hindsight_', '').replace('.mp4', '')
                html += f"<a href='/{f}'>{clean_name}</a>"




                
            html += "</body></html>"
            self.wfile.write(html.encode())
            
        # 3. Serve the actual video files if clicked
        else:
            super().do_GET()

if __name__ == "__main__":
    print("Unified Hub active on port 8000...")
    HTTPServer(('0.0.0.0', 8000), HubHandler).serve_forever()
