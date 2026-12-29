import base64
import hashlib

def make_clues(flags: dict[str,str]) -> None:
    print("==== Generate CTF Clues ====\n")
    for name, flag in flags.items():
        b64 = base64.b64encode(flag.encode("utf-8")).decode("ascii")
        sha256 = hashlib.sha256(flag.encode("utf-8")).hexdigest()
        print(f"[{name}]")
        print(f"Base64: {b64}")
        print(f"SHA-256: {sha256}\n")
if __name__=="__main__":
    sample_flags = {
        "flag_1_comments":"CTF{html_comments_are_public}",
        "flag_2_base64": "CTF{base64_is_encoding_not_encryption}",
        "flag_3_console": "CTF{devtools_console_ftw}",
    }
    make_clues(sample_flags)