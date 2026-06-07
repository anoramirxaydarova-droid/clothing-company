from flask import Flask
import socket

app = Flask(__name__)

@app.route('/')
def home():
    hostname = socket.gethostname()
    return f'''
    <html>
    <body style="font-family:Arial; text-align:center; padding:50px; background:#f0f8ff">
        <h1>Clothing Company ERP Portal</h1>
        <p>Server: <b>{hostname}</b></p>
        <p>ERP | CRM | WMS tizimlar ishlayapti</p>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)