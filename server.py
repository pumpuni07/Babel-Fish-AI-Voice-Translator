import os
import json
import base64
from flask import Flask, request, send_file, Response
from flask_cors import CORS
from worker import speech_to_text, text_to_speech, watsonx_process_message
from config import FLASK_HOST, FLASK_PORT, FLASK_DEBUG

# Point Flask's template and static folders to the same directory as this file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__,
            template_folder=BASE_DIR,
            static_folder=BASE_DIR,
            static_url_path='/static')
CORS(app, resources={r"/*": {"origins": "*"}})


@app.route('/', methods=['GET'])
def index():
    return send_file(os.path.join(BASE_DIR, 'index.html'))


@app.route('/speech-to-text', methods=['POST'])
def speech_to_text_route():
    print("Processing Speech-to-Text")
    audio_binary = request.data
    text = speech_to_text(audio_binary)

    response = app.response_class(
        response=json.dumps({'text': text}),
        status=200,
        mimetype='application/json'
    )
    print(response)
    print(response.data)
    return response


@app.route('/process-message', methods=['POST'])
def process_message_route():
    user_message = request.json['userMessage']
    print('user_message:', user_message)

    voice = request.json['voice']
    print('voice:', voice)

    watsonx_response_text = watsonx_process_message(user_message)
    watsonx_response_text = os.linesep.join(
        [s for s in watsonx_response_text.splitlines() if s]
    )

    watsonx_response_speech = text_to_speech(watsonx_response_text, voice)
    watsonx_response_speech = base64.b64encode(
        watsonx_response_speech
    ).decode('utf-8')

    response = app.response_class(
        response=json.dumps({
            "watsonxResponseText":   watsonx_response_text,
            "watsonxResponseSpeech": watsonx_response_speech
        }),
        status=200,
        mimetype='application/json'
    )
    print(response)
    return response


if __name__ == '__main__':
    app.run(host=FLASK_HOST, port=FLASK_PORT, debug=FLASK_DEBUG)
