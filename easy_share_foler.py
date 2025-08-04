import os
import sys
from http.server import SimpleHTTPRequestHandler, HTTPServer

def start_http_server(folder_path, port=8080):
    os.chdir(folder_path)
    httpd = HTTPServer(("0.0.0.0", port), SimpleHTTPRequestHandler)
    print(f"HTTP server running at http://0.0.0.0:{port}/")
    httpd.serve_forever()

def main():
    folder_path = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
    if not os.path.isdir(folder_path):
        print(f"Error: {folder_path} is not a valid directory.")
        sys.exit(1)

    # Start HTTP server
    start_http_server(folder_path)

if __name__ == "__main__":
    main()