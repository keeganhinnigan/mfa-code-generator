import qrcode
from PIL import Image

import sys
args = sys.argv


# Build the authenticator URI from provided details.
def build_uri(issuer, account, secret):
    return f"otpauth://totp/{issuer}:{account}?secret={secret}&issuer={issuer}"


# Create the QR code.
def create_qr_code(service, account, secret):

    # Create a URI
    uri = build_uri(service, account, secret)

    # Generate a new QR code.
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,                
        border=4                     
    )

    qr.add_data(uri)
    qr.make(fit=True)

    # Create image
    img = qr.make_image(fill_color="black", back_color="white")

    # Save to file
    img.save("qrcode.png")
    img = Image.open("qrcode.png")
    img.show()

    print("QR code saved as qrcode.png")
    exit(0)


# Main function takes flags from command line.
def main():
    # Check for service flag.
    if "--service" in args:
        index = args.index("--service") + 1

        if index < len(args):
            service = args[index]
    else:
        print("No service provided. Use `--service` flag to set one.")
        exit(8)


    # Check for account flag.
    if "--account" in args:
        index = args.index("--account") + 1

        if index < len(args):
            account = args[index]
    else:
        print("No account provided. Use `--account` flag to set one.")
        exit(8)


    # Check for secret flag.
    if "--secret" in args:
        index = args.index("--secret") + 1

        if index < len(args):
            secret = args[index]
    else:
        print("No secret provided. Use `--secret` flag to set one.")
        exit(8)

    
    # If flags exist, create the QR code.
    create_qr_code(service, account, secret)            


# Run the script
if __name__ == "__main__":
    main()
