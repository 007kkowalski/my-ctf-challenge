import base64
import hashlib

EXPECTED_HASHES = {
    "flag_1_comments": hashlib.sha256(b"CTF{html_comments_are_public}").hexdigest(),
    "flag_2_base64": hashlib.sha256(b"CTF{base64_is_encoding_not_encryption}").hexdigest(),
    "flag_3_console": hashlib.sha256(b"CTF{devtools_console_ftw}").hexdigest(),
}


def decode_b64(encoded: str) -> str:
    return base64.b64decode(encoded.encode("ascii")).decode("utf-8")


def verify_flag(name: str, guess: str) -> bool:
    expected = EXPECTED_HASHES.get(name)
    if not expected:
        return False
    actual = hashlib.sha256(guess.strip().encode("utf-8")).hexdigest()
    return actual == expected


if __name__ == "__main__":
    sample_b64 = "Q1RGe2Jhc2U2NF9pc19lbmNvZGluZ19ub3RfZW5jcnlwdGlvbn0="
    decoded = decode_b64(sample_b64)
    print(f"Decoded sample : {decoded}")
    print(f"Flag 2 valid   : {verify_flag('flag_2_base64', decoded)}")