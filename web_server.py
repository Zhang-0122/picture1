from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            html_content = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Python Web 服务器</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
        h1 { color: #2c3e50; }
        .card { background: #f8f9fa; padding: 20px; border-radius: 8px; margin: 10px 0; }
        .endpoint { color: #3498db; font-family: monospace; }
    </style>
</head>
<body>
    <h1>🚀 Python Web 服务器</h1>
    <p>服务已在端口 8080 上运行！</p>
    
    <div class="card">
        <h3>可用接口</h3>
        <ul>
            <li><span class="endpoint">GET /</span> - 当前页面</li>
            <li><span class="endpoint">GET /api/hello</span> - 问候语</li>
            <li><span class="endpoint">GET /api/time</span> - 当前时间</li>
            <li><span class="endpoint">GET /api/info</span> - 服务器信息</li>
        </ul>
    </div>
    
    <div class="card">
        <h3>使用示例</h3>
        <p>在浏览器中访问：</p>
        <code>http://localhost:8080/api/hello?name=你的名字</code>
    </div>
</body>
</html>
"""
            self.wfile.write(html_content.encode('utf-8'))
        
        elif self.path.startswith('/api/hello'):
            self.send_response(200)
            self.send_header('Content-type', 'application/json; charset=utf-8')
            self.end_headers()
            import urllib.parse
            params = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            name = params.get('name', ['朋友'])[0]
            response = json.dumps({'message': f'你好，{name}！', 'status': 'success'}, ensure_ascii=False)
            self.wfile.write(response.encode('utf-8'))
        
        elif self.path == '/api/time':
            self.send_response(200)
            self.send_header('Content-type', 'application/json; charset=utf-8')
            self.end_headers()
            from datetime import datetime
            response = json.dumps({
                'current_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'timestamp': int(datetime.now().timestamp())
            }, ensure_ascii=False)
            self.wfile.write(response.encode('utf-8'))
        
        elif self.path == '/api/info':
            self.send_response(200)
            self.send_header('Content-type', 'application/json; charset=utf-8')
            self.end_headers()
            import platform, os
            response = json.dumps({
                'server': 'Python HTTP Server',
                'platform': platform.system(),
                'python_version': platform.python_version(),
                'pid': os.getpid()
            }, ensure_ascii=False)
            self.wfile.write(response.encode('utf-8'))
        
        else:
            self.send_response(404)
            self.send_header('Content-type', 'application/json; charset=utf-8')
            self.end_headers()
            response = json.dumps({'error': '页面未找到', 'status': 'error'}, ensure_ascii=False)
            self.wfile.write(response.encode('utf-8'))

def run_server(port=8080):
    server_address = ('', port)
    httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
    print(f"🌐 服务器已启动，监听端口 {port}")
    print(f"📍 访问地址: http://localhost:{port}")
    print(f"📡 API接口: http://localhost:{port}/api/hello")
    print("按 Ctrl+C 停止服务器")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n✅ 服务器已停止")
        httpd.server_close()

if __name__ == '__main__':
    run_server(8080)