import re

# Step 1: Load all transcripts
files = ["part_000_transcript.txt", "part_001_transcript.txt", "part_002_transcript.txt"]
raw_text = ""

for f in files:
    try:
        with open(f, "r", encoding="utf-8") as file:
            raw_text += " " + file.read()
    except:
        print(f"⚠️ Could not read {f}")

# Step 2: Clean spacing
text = re.sub(r"\s+", " ", raw_text).strip()

# Step 3: Split into question–answer pairs
# (We detect words like "Doctor ." "Patient .")
chunks = re.split(r"(Doctor|Patient)\s*\.\s*", text)
chunks = [c.strip() for c in chunks if c.strip()]

final_output = ""

# Step 4: Rebuild clean conversation
i = 0
while i < len(chunks) - 1:
    speaker = chunks[i]
    content = chunks[i+1]

    # Combine cleanly
    final_output += f"{speaker}: {content}\n\n"

    i += 2

# Step 5: Save output
with open("FINAL_IVF_CONVERSATION.txt", "w", encoding="utf-8") as f:
    f.write(final_output)

# Step 6: Print in CMD
print("\n\n--- CLEAN DOCTOR–PATIENT IVF CONVERSATION ---\n")
print(final_output)
print("\nSaved to FINAL_IVF_CONVERSATION.txt")
