# transcribe_chunked.py
import os
import time
from pydub import AudioSegment
import speech_recognition as sr

AUDIO_FILE = "PEG550- first meeting.m4a"
OUT_TXT = "PEG550_transcript_chunked.txt"
CHUNK_MS = 60 * 1000   # 60 seconds per chunk
MAX_RETRIES = 3
RETRY_BACKOFF = 2.0    # seconds (exponential backoff multiplier)

def chunk_audio(path, chunk_ms=CHUNK_MS):
    audio = AudioSegment.from_file(path)
    chunks = []
    for i in range(0, len(audio), chunk_ms):
        chunk = audio[i:i + chunk_ms]
        chunk_path = f"chunk_{i//chunk_ms:03d}.wav"
        chunk.export(chunk_path, format="wav")
        chunks.append(chunk_path)
    return chunks

def transcribe_chunk(path, recognizer, retries=MAX_RETRIES):
    with sr.AudioFile(path) as src:
        audio = recognizer.record(src)
    attempt = 0
    while attempt < retries:
        try:
            return recognizer.recognize_google(audio, language="pt-BR")
        except sr.RequestError as e:
            attempt += 1
            wait = RETRY_BACKOFF ** attempt
            print(f"RequestError on {path}: attempt {attempt}/{retries}. Backing off {wait}s.")
            time.sleep(wait)
        except sr.UnknownValueError:
            print(f"Warning: Could not understand chunk {path}. Skipping.")
            return ""
    print(f"Failed after {retries} retries for {path}.")
    return ""

def main():
    if not os.path.exists(AUDIO_FILE):
        print("Audio file not found:", AUDIO_FILE)
        return

    print("Splitting audio into chunks...")
    chunks = chunk_audio(AUDIO_FILE)

    recognizer = sr.Recognizer()
    all_text = []
    for i, c in enumerate(chunks):
        print(f"Transcribing chunk {i+1}/{len(chunks)} -> {c}")
        text = transcribe_chunk(c, recognizer)
        all_text.append(text)
        # optional: remove chunk file to save disk
        os.remove(c)

    final = "\n\n".join([t for t in all_text if t.strip()])
    with open(OUT_TXT, "w", encoding="utf-8") as f:
        f.write(final)
    print("Transcription complete. Saved to", OUT_TXT)

if __name__ == "__main__":
    main()
