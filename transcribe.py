import whisper

print("Loading model...")
model = whisper.load_model("small")

audio_path = "ivf_conversation_35keywords.wav"

print("Transcribing...")
result = model.transcribe(audio_path)

print("\n--- IVF TRANSCRIPT ---\n")
print(result["text"])
