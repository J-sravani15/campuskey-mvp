# CampusKey - Passwordless Authentication System

## Overview
CampusKey is a secure passwordless authentication system using QR-based login and challenge-response mechanism.

## Features
- Passwordless login
- QR-based authentication
- Cross-device verification
- Simulated biometric approval

## Tech Stack
- Frontend: HTML, CSS, JavaScript
- Backend: FastAPI (Python)

## How to Run

### Backend
cd backend  
python -m uvicorn main:app --host 0.0.0.0 --port 8000  

### Frontend
cd frontend  
python -m http.server 5501  

Open:
http://localhost:5501/login.html

## Workflow
1. User enters Campus ID  
2. QR code is generated  
3. User verifies on another device  
4. Access granted securely  

## Future Scope
- Real biometric integration (WebAuthn)
- Device trust management
- Cloud deployment
