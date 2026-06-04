# MFA Code Generator
A simple script to generate MFA QR codes that can be scanned using apps like Google Authenticator or Authy. By providing your secret key and account details, the script will create a scannable QR code.


## Install & Setup
### 1. Create Virtual Environment.
Initialize the virtual environment.
```bash
python -m venv .venv
```
Activate the virtual environment.
```bash
source .venv/Scripts/activate   # Linux / Mac
.venv/Scripts/activate   # Windows
```
Install requirements.
```bash
pip install -r requirements.txt
```

### 2. Run The Script
Use the following command to create your authentictor code.
```bash
python main.py --service <name-of-service> --account <account-name> --secret <secret-key>
```
