import requests
from config import (
    WATSONX_API_KEY, WATSONX_PROJECT_ID, WATSONX_URL,
    STT_BASE_URL, TTS_BASE_URL, TARGET_LANGUAGE
)

# ──────────────────────────────────────────────
# Watsonx / IBM Watson Machine Learning setup
# ──────────────────────────────────────────────
from ibm_watson_machine_learning.foundation_models import Model
from ibm_watson_machine_learning.metanames import GenTextParamsMetaNames as GenParams
from ibm_watson_machine_learning.foundation_models.utils.enums import DecodingMethods

credentials = {
    "url":    WATSONX_URL,
    "apikey": WATSONX_API_KEY,
}

model_id = "mistralai/mistral-medium-2505"

parameters = {
    GenParams.DECODING_METHOD: DecodingMethods.GREEDY,
    GenParams.MIN_NEW_TOKENS: 1,
    GenParams.MAX_NEW_TOKENS: 1024,
}

model = Model(
    model_id=model_id,
    params=parameters,
    credentials=credentials,
    project_id=WATSONX_PROJECT_ID,
)


# ──────────────────────────────────────────────
# Speech-to-Text
# ──────────────────────────────────────────────
def speech_to_text(audio_binary):
    """Convert raw audio bytes → transcribed text string."""
    api_url = STT_BASE_URL + "/speech-to-text/api/v1/recognize"
    params  = {"model": "en-US_Multimedia"}

    response = requests.post(api_url, params=params, data=audio_binary).json()

    text = "null"
    while bool(response.get("results")):
        print("Speech-to-Text response:", response)
        text = (
            response.get("results")
            .pop()
            .get("alternatives")
            .pop()
            .get("transcript")
        )
        print("Recognised text:", text)
        return text

    return text


# ──────────────────────────────────────────────
# Text-to-Speech
# ──────────────────────────────────────────────
def text_to_speech(text, voice=""):
    """Convert a text string → WAV audio bytes."""
    api_url = TTS_BASE_URL + "/text-to-speech/api/v1/synthesize?output=output_text.wav"

    if voice and voice != "default":
        api_url += "&voice=" + voice

    headers = {
        "Accept":       "audio/wav",
        "Content-Type": "application/json",
    }
    json_data = {"text": text}

    response = requests.post(api_url, headers=headers, json=json_data)
    print("Text-to-Speech response:", response)
    return response.content


# ──────────────────────────────────────────────
# Watsonx translation
# ──────────────────────────────────────────────
def watsonx_process_message(user_message):
    """
    Translate an English input into the TARGET_LANGUAGE set in config.py.
    Returns only the translated text — no preamble, no formatting.
    """
    prompt = f"""
Translate the following English sentence into {TARGET_LANGUAGE}.
Reply ONLY with the translation, no explanations, no formatting, no extra text.

English: {user_message}
{TARGET_LANGUAGE}:
"""
    response_text = model.generate_text(prompt=prompt)
    print("Watsonx response:", response_text)
    return response_text.strip()
