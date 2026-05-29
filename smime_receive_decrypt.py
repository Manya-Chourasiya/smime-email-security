import subprocess
import sys
import os

encrypted_file = "received_encrypted.pem"
signed_file = "signed_message.pem"
final_output = "final_message.txt"

print("\n📩 Paste FULL encrypted S/MIME content")
print("Include -----BEGIN PKCS7----- to -----END PKCS7-----")
print("Press ENTER twice when done\n")

# -------- INPUT --------
lines = []
while True:
    try:
        line = input()
        if line.strip() == "":
            break
        lines.append(line)
    except EOFError:
        break

if not lines:
    print("❌ No encrypted data provided.")
    sys.exit(1)

with open(encrypted_file, "w") as f:
    f.write("\n".join(lines))

# -------- STEP 1: DECRYPT --------
decrypt = subprocess.run(
    [
        "openssl", "smime", "-decrypt",
        "-in", encrypted_file,
        "-inform", "PEM",
        "-recip", "receiver_cert.pem",
        "-inkey", "receiver_private.pem",
        "-out", signed_file
    ],
    capture_output=True,
    text=True
)

if decrypt.returncode != 0:
    print("❌ Decryption failed\n", decrypt.stderr)
    sys.exit(1)

# -------- STEP 2: VERIFY SIGNATURE --------
verify = subprocess.run(
    [
        "openssl", "smime", "-verify",
        "-in", signed_file,
        "-inform", "PEM",
        "-CAfile", "sender_cert.pem",
        "-out", final_output
    ],
    capture_output=True,
    text=True
)

if verify.returncode != 0:
    print("❌ Signature verification failed\n", verify.stderr)
    sys.exit(1)

# -------- OUTPUT --------
print("\n✅ Decryption + Signature verification successful!\n")
print("🔓 FINAL DECRYPTED MESSAGE:\n")
print("-" * 40)

with open(final_output, "r", encoding="utf-8", errors="ignore") as f:
    print(f.read())

print("-" * 40)
