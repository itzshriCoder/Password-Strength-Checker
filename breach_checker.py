import hashlib
import requests

def check_breach(password):

    sha1_password = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()

    prefix = sha1_password[:5]
    suffix = sha1_password[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return False, 0

        for line in response.text.splitlines():

            hash_suffix, count = line.split(":")

            if hash_suffix == suffix:
                return True, int(count)

        return False, 0

    except requests.RequestException:
        return False, 0