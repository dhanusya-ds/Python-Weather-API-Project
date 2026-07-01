'''import re


def get_email():
    return input("Enter your email: ").strip()


def validate_email(email):
    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    return re.match(pattern, email)


def authenticate():
    try:
        email = get_email()

        if email == "":
            raise ValueError("Email cannot be empty.")

        if validate_email(email):
            print("\nAuthentication Successful ✅")
        else:
            print("\nInvalid Email ❌")

    except ValueError as e:
        print("Error:", e)

    except Exception as e:
        print("Unexpected Error:", e)


def main():
    authenticate()


if __name__ == "__main__":
    main()'''

from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = [
    "openid",
    "https://www.googleapis.com/auth/userinfo.email",
    "https://www.googleapis.com/auth/userinfo.profile",
]

def authenticate():
    flow = InstalledAppFlow.from_client_secrets_file(
        "client_secret.json",
        SCOPES,
    )
    credentials = flow.run_local_server(port=0)
    return credentials

def main():
    try:
        credentials = authenticate()
        print("Authentication Successful!")
        # Next step: use the credentials to request the user's profile
        # and print their email.
    except Exception as e:
        print(f"Authentication failed: {e}")

if __name__ == "__main__":
    main()