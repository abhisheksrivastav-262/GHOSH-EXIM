from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import mimetypes

ROOT = Path(__file__).resolve().parent

class WebsiteHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        requested = ROOT / self.path.lstrip('/').split('?', 1)[0]
        if not requested.exists() and not Path(self.path).suffix:
            self.path = '/index.html'
        return super().do_GET()

ThreadingHTTPServer(('0.0.0.0', 4173), WebsiteHandler).serve_forever()
