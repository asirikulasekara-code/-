අන්න බලන්න, මම සම්පූර්ණ කේතය ආයෙත් මේ යටින් පේස්ට් කළා. මේ තියෙන්නේ සම්පූර්ණ හරි කේතය. පරණ ටික මකලා මේක පේස්ට් කරන්න.
from flask import Flask, render_template_string, Response
from gtts import gTTS
import io

app = Flask(__name__)

# දත්ත ව්‍යුහය
tripitaka_data = {
    "දීඝ නිකාය": {
        "1. සීලක්ඛන්ධ වග්ගය": [
            "බ්‍රහ්මජාල සූත්‍රය",
            "සාමඤ්ඤඵල සූත්‍රය"
        ],
        "2. මහා වග්ගය": [
            "මහාපාදාන සූත්‍රය",
            "මහා පරිනිබ්බාන සූත්‍රය"
        ],
        "3. පාතික වග්ගය": [
            "පාතික සූත්‍රය",
            "ලක්ඛණ සූත්‍රය"
        ]
    }
}

@app.route('/speak/<text>')
def speak(text):
    tts = gTTS(text=text, lang='si')
    fp = io.BytesIO()
    tts.write_to_fp(fp)
    fp.seek(0)
    return Response(fp.read(), mimetype="audio/mp3")

@app.route('/')
def index():
    html_content = '''
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="UTF-8">
    <style>
        body { font-family: sans-serif; margin: 20px; line-height: 1.6; }
        h1 { color: #333; }
        h2 { color: #555; margin-top: 20px; }
        h3 { color: #777; margin-left: 15px; }
        ul { list-style-type: none; }
        li { margin-bottom: 5px; }
        .play-btn { cursor: pointer; color: blue; margin-left: 10px; }
    </style>
    </head>
    <body>
        <h1>එන්න ත්‍රිපිටකය අහන්න</h1>
    '''
    
    for nikaya, vaggas in tripitaka_data.items():
        html_content += f'<h2>{nikaya}</h2>'
        html_content += '<ul>'
        for vagga, suttas in vaggas.items():
            html_content += f'<li><h3>{vagga}</h3><ul>'
            for sutta in suttas:
                speak_url = f'/speak/{sutta}'
                html_content += f'<li>{sutta} <span class="play-btn" onclick="new Audio(\'{speak_url}\').play()">▶ අහන්න</span></li>'
            html_content += '</ul></li>'
        html_content += '</ul>'
        
    html_content += '''
    </body>
    </html>
    '''
    return render_template_string(html_content)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

