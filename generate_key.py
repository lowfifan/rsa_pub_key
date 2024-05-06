import rsa
import sys
import shutil
import os
import socket

def generate_keypair(hostname):
    (pubkey, privkey) = rsa.newkeys(2048, poolsize=4)
    privkey_file = open(f"{hostname}", "wb")
    privkey_str = privkey.save_pkcs1()
    privkey_file.write(privkey_str)
    privkey_file.close()
    pubkey_file = open(f"{hostname}.pub", "wb")
    pubkey_str = pubkey.save_pkcs1()
    pubkey_file.write(pubkey_str)
    pubkey_file.close()

hostname = socket.gethostname()
generate_keypair(hostname)
out_path = f"../{hostname}"
current_path = f"./{hostname}"
if os.path.exists("out_path"):
    os.remove("outpath")
shutil.move(current_path, out_path)
