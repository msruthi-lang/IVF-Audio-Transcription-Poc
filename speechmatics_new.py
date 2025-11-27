import requests
import json
import time

# -----------------------------------------------------------
# 🔑 Your Speechmatics API Key
# 👉 IMPORTANT: Put your NEW API KEY inside the quotes
# -----------------------------------------------------------
API_KEY = "r1HSDHlSI31LgNmkDj88U1Qd5N4X7Run"

# -----------------------------------------------------------
# 🎧 The audio file you want to transcribe
# 👉 Start with part_000.wav
# -----------------------------------------------------------
AUDIO_FILE = "part_002.wav"


# Speechmatics endpoint
URL = "https://asr.api.speechmatics.com/v2/jobs/"

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

# -----------------------------------------------------------
# 📝 Speechmatics job configuration
# -----------------------------------------------------------
config = {
    "type": "transcription",
    "transcription_config": {
        "language": "en"
    }
}

files = {
    "config": (None, json.dumps(config), "application/json"),
    "data_file": (AUDIO_FILE, open(AUDIO_FILE, "rb"))
}

print("Uploading audio to Speechmatics...\n")

# -----------------------------------------------------------
# 📤 Step 1 — Create transcription job
# -----------------------------------------------------------
response = requests.post(URL, headers=headers, files=files)

# If response is not JSON (like 413 errors), show raw text
print("\nHTTP STATUS:", response.status_code)
if response.status_code != 200 and response.status_code != 201:
    print("RAW RESPONSE TEXT:", response.text)

try:
    job_info = response.json()
except:
    print("\n❗ ERROR: Could not decode JSON. Job not created.")
    exit()

print("\n--- Job Response ---")
print(job_info)

job_id = job_info.get("id")

if not job_id:
    print("\n❗ ERROR: No job ID returned. Cannot continue.")
    exit()

print(f"\n📌 Job ID: {job_id}\n")
print("Waiting for final transcript...\n")

# -----------------------------------------------------------
# 📥 Step 2 — Poll for transcript until ready
# -----------------------------------------------------------
RESULT_URL = f"{URL}{job_id}/transcript"

while True:
    time.sleep(4)
    r = requests.get(RESULT_URL, headers=headers)

    if r.status_code == 200:
        result = r.json()
        break
    elif r.status_code == 404:
        print("⏳ Job not ready yet...")
    else:
        print("\n❗ Unexpected error:", r.status_code, r.text)
        exit()

# -----------------------------------------------------------
# 🧾 Step 3 — Extract clean transcript
# -----------------------------------------------------------
print("\n--- RAW TRANSCRIPT COLLECTED ---\n")
print("(showing first part only...)")
print(str(result)[:800], " ... (truncated)\n")

# Speechmatics returns a list of word objects
if not isinstance(result, dict) or "results" not in result:
    print("\n❗ No plain text returned - transcription issue.")
    exit()

words = []
for item in result["results"]:
    if item.get("type") == "word" and "alternatives" in item:
        words.append(item["alternatives"][0]["content"])
    elif item.get("type") == "punctuation":
        words.append(item["alternatives"][0]["content"])

plain_text = " ".join(words)

print("\n--- CLEAN TRANSCRIPT ---\n")
print(plain_text)

# -----------------------------------------------------------
# 💾 Step 4 — Save clean transcript to file
# -----------------------------------------------------------
output_file = AUDIO_FILE.replace(".wav", "_transcript.txt")

with open(output_file, "w", encoding="utf-8") as f:
    f.write(plain_text)

print(f"\n📁 Transcript saved to: {output_file}\n")
