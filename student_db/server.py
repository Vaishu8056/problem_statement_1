from http.server import HTTPServer,BaseHTTPRequestHandler
import json
students=[
    {"student":"Nick","score":70},
    {"student":"Aisha","score":96},
    {"student":"Riya","score":88},
    {"student":"Reena","score":75},
    {"student":"Neo","score":67}
]
class StudentHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type","application/json")
        self.end_headers()
        self.wfile.write(json.dumps(students).encode())
server=HTTPServer(("localhost",8000),StudentHandler)
print("server running at http://localhost:8000")
server.serve_forever()
