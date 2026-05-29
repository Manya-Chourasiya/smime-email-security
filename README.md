# S/MIME Email Security System

A cybersecurity-focused project demonstrating secure email communication using S/MIME (Secure/Multipurpose Internet Mail Extensions).

The project implements email encryption, digital signatures, certificate-based authentication, and secure message transmission using X.509 certificates and OpenSSL.

---

## Features

* S/MIME Email Encryption
* Digital Signatures
* X.509 Certificate-Based Authentication
* Secure Email Transmission
* Signature Verification
* Confidentiality Protection
* Integrity Verification
* SMTP over TLS Communication

---

## Technologies Used

* Python
* OpenSSL
* X.509 Certificates
* SMTP
* TLS
* Cryptography Concepts

---

## Concepts Demonstrated

* Public Key Infrastructure (PKI)
* Certificate-Based Security
* Digital Signatures
* Authentication
* Confidentiality
* Integrity Verification
* Secure Email Communication
* Trust Chain Validation

---

## Project Structure

```bash
smime_send_mail.py          # Sign and encrypt email
smime_receive_decrypt.py    # Decrypt and verify email
Project_Report.pdf          # Project documentation
.gitignore                  # Excludes sensitive files
```

---

## Security Note

Private keys, certificates, and generated encrypted messages are intentionally excluded from this repository.

Generate your own certificates before running the project.

The .gitignore file prevents accidental upload of sensitive cryptographic material.

---

## How It Works

### Sender Workflow

1. Create plaintext email message.
2. Digitally sign the message using sender certificate and private key.
3. Encrypt the signed message using receiver certificate.
4. Send encrypted email via SMTP over TLS.

### Receiver Workflow

1. Receive encrypted S/MIME email.
2. Decrypt message using receiver private key.
3. Verify digital signature using sender certificate.
4. Extract and display original plaintext message.

---

## Security Properties Achieved

* Confidentiality
* Integrity
* Authentication
* Non-Repudiation

---

## Learning Outcomes

This project helped in understanding:

* S/MIME architecture
* X.509 certificate usage
* Public Key Infrastructure (PKI)
* Certificate Authority trust models
* Secure email communication
* Digital signature workflows
* Cryptographic security practices

---

## Future Enhancements

* GUI-based secure email client
* Certificate management dashboard
* Multi-user support
* Automated certificate validation
* Enterprise email integration

---
## Screenshots

### S/MIME Encryption & Signing Process

![S/MIME Encryption](screenshots/smime-encryption-process.png)

### S/MIME Decryption & Signature Verification

![S/MIME Verification](screenshots/smime-decryption-verification.png)

### Encrypted Email Received in Gmail

![S/MIME Email](screenshots/smime-email-received.png)

## Author

Manya Chourasiya
