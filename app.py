from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import sqlite3

def init_db():
    conn = sqlite3.connect("telemetry.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            device TEXT,
            temp REAL,
            volt REAL
        )
    """)
    conn.commit()
    conn.close()

class TelemetryHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_url = urlparse(self.path)
        
        # Route A: Handle incoming data from the device
        if parsed_url.path == "/log":
            query_params = parse_qs(parsed_url.query)
            
            # Extract parameters safely with clean indexing fallback
            device_name = query_params.get("device", ["Unknown"])[0]
            temperature = query_params.get("temp", [0.0])[0]
            voltage = query_params.get("volt", [0.0])[0]
            
            conn = sqlite3.connect("telemetry.db")
            cursor = conn.cursor()
            cursor.execute("INSERT INTO logs (device, temp, volt) VALUES (?, ?, ?)", 
                           (device_name, float(temperature), float(voltage)))
            conn.commit()
            conn.close()
            
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Data logged successfully!")
            print(f" Saved Database Record: {device_name} | Temp: {temperature}C | Volt: {voltage}V")
            return

        # Route B: Active Real-Time Diagnostics Panel Dashboard
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        
        conn = sqlite3.connect("telemetry.db")
        cursor = conn.cursor()
        cursor.execute("SELECT timestamp, device, temp, volt FROM logs ORDER BY id DESC")
        rows = cursor.fetchall()
        conn.close()
        
        table_rows = ""
        for row in rows:
            table_rows += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}&deg;C</td><td>{row[3]}V</td></tr>"
            
        html_dashboard = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>IoT Telemetry Dashboard</title>
            <meta http-equiv="refresh" content="3">
            <style>
                body { font-family: 'Segoe UI', Arial, sans-serif; margin: 40px; background-color: #f4f7f6; color: #333; }
                .container { max-width: 900px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
                h2 { color: #007bff; margin-top: 0; }
                table { width: 100%; border-collapse: collapse; margin-top: 20px; }
                th, td { padding: 12px; border-bottom: 1px solid #eee; text-align: left; }
                th { background-color: #007bff; color: white; font-weight: 600; }
                tr:hover { background-color: #f9f9f9; }
            </style>
        </head>
        <body>
            <div class="container">
                <h2> Live IoT Telemetry Logs</h2>
                <p>Dashboard is live-streaming. Page auto-refreshes every 3 seconds.</p>
                <table>
                    <thead>
                        <tr><th>Timestamp</th><th>Device ID</th><th>Temperature</th><th>Voltage</th></tr>
                    </thead>
                    <tbody>
                        """ + table_rows + """
                    </tbody>
                </table>
            </div>
        </body>
        </html>
        """
        self.wfile.write(bytes(html_dashboard, "utf-8"))

if __name__ == "__main__":
    init_db()
    server_address = ('localhost', 8000)
    httpd = HTTPServer(server_address, TelemetryHandler)
    print("Python Telemetry Engine listening on http://localhost:8000 ...")
    httpd.serve_forever()
