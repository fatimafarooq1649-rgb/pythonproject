from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html>
    <body style="background:#1a0533;color:white;font-family:Georgia;margin:0;padding:0">

    <!-- Navbar -->
    <nav style="background:#ff69b4;padding:15px 30px;display:flex;justify-content:space-between">
      <span style="font-size:24px;font-weight:bold;color:#1a0533">Fatima Flask App</span>
      <span style="color:#1a0533">Home | Routes | About</span>
    </nav>

    <!-- Hero -->
    <div style="text-align:center;margin-top:60px">
      <h1 style="color:#ff69b4;font-size:50px">Fatima Python Flask App 🐍</h1>
      <p style="font-size:20px">Built with Python Flask | Running in Docker</p>
      <hr style="border:1px solid #ff69b4;width:50%">
    </div>

    <!-- Info Cards -->
    <div style="display:flex;justify-content:center;gap:20px;margin-top:40px;flex-wrap:wrap">
      <div style="background:#2d0a4e;padding:25px;border-radius:10px;width:180px;border:1px solid #ff69b4;text-align:center">
        <h2 style="color:#ff69b4">🐍</h2>
        <h3 style="color:#ff69b4">Python 3.9</h3>
        <p>Backend Language</p>
      </div>
      <div style="background:#2d0a4e;padding:25px;border-radius:10px;width:180px;border:1px solid #ff69b4;text-align:center">
        <h2 style="color:#ff69b4">⚡</h2>
        <h3 style="color:#ff69b4">Flask</h3>
        <p>Web Framework</p>
      </div>
      <div style="background:#2d0a4e;padding:25px;border-radius:10px;width:180px;border:1px solid #ff69b4;text-align:center">
        <h2 style="color:#ff69b4">🐳</h2>
        <h3 style="color:#ff69b4">Docker</h3>
        <p>Containerized App</p>
      </div>
      <div style="background:#2d0a4e;padding:25px;border-radius:10px;width:180px;border:1px solid #ff69b4;text-align:center">
        <h2 style="color:#ff69b4">🌐</h2>
        <h3 style="color:#ff69b4">Port 5000</h3>
        <p>Running Live</p>
      </div>
    </div>

    <!-- Routes -->
    <div style="text-align:center;margin-top:40px;padding:20px">
      <h2 style="color:#ff69b4">Available Routes</h2>
      <table style="margin:auto;border-collapse:collapse;width:50%">
        <tr style="background:#ff69b4;color:#1a0533">
          <th style="padding:10px">Route</th>
          <th style="padding:10px">Description</th>
        </tr>
        <tr><td style="padding:10px;border:1px solid #ff69b4">/</td>
        <td style="padding:10px;border:1px solid #ff69b4">Home Page</td></tr>
        <tr><td style="padding:10px;border:1px solid #ff69b4">/about</td>
        <td style="padding:10px;border:1px solid #ff69b4">About Fatima</td></tr>
        <tr><td style="padding:10px;border:1px solid #ff69b4">/skills</td>
        <td style="padding:10px;border:1px solid #ff69b4">Skills Page</td></tr>
      </table>
    </div>

    <!-- Footer -->
    <div style="background:#ff69b4;text-align:center;padding:15px;margin-top:40px">
      <p style="color:#1a0533;margin:0">© 2024 Fatima Farooq | fatima.farooq1649@gmail.com</p>
    </div>

    </body>
    </html>
    '''

@app.route('/about')
def about():
    return '''
    <html>
    <body style="background:#1a0533;color:white;font-family:Georgia;text-align:center">
    <nav style="background:#ff69b4;padding:15px;text-align:center">
      <span style="font-size:24px;font-weight:bold;color:#1a0533">Fatima Flask App</span>
    </nav>
    <h1 style="color:#ff69b4;margin-top:60px">About Fatima 🌸</h1>
    <p style="font-size:18px;max-width:600px;margin:auto">
      I am Fatima Farooq, a Computer Science student passionate about
      web development, Docker, and cloud technologies.
    </p>
    <a href="/" style="color:#ff69b4;font-size:18px;margin-top:30px;display:block">← Back Home</a>
    </body>
    </html>
    '''

@app.route('/skills')
def skills():
    return '''
    <html>
    <body style="background:#1a0533;color:white;font-family:Georgia;text-align:center">
    <nav style="background:#ff69b4;padding:15px;text-align:center">
      <span style="font-size:24px;font-weight:bold;color:#1a0533">Fatima Flask App</span>
    </nav>
    <h1 style="color:#ff69b4;margin-top:60px">My Skills 💻</h1>
    <ul style="list-style:none;font-size:18px">
      <li style="color:#ff69b4;margin:10px">✔ Python</li>
      <li style="color:#ff69b4;margin:10px">✔ Flask</li>
      <li style="color:#ff69b4;margin:10px">✔ Docker</li>
      <li style="color:#ff69b4;margin:10px">✔ Linux</li>
      <li style="color:#ff69b4;margin:10px">✔ MySQL</li>
    </ul>
    <a href="/" style="color:#ff69b4;font-size:18px;margin-top:30px;display:block">← Back Home</a>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
