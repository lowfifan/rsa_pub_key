import rsa
import sys
import shutil
import os
import socket


(pubkey, privkey) = rsa.newkeys(2048, poolsize=4)

privkey_str = privkey.save_pkcs1()


pubkey_str = pubkey.save_pkcs1()

hostname = socket.gethostname()
priv_out_path = f"../rsa_priv_key/"
priv_file_path = os.path.join(priv_out_path, f"{hostname}")

if not os.path.exists(priv_out_path):
    os.mkdir(priv_out_path)

if os.path.exists(priv_file_path):
    os.remove(priv_file_path)

privkey_file = open(priv_file_path, "wb")
privkey_file.write(privkey_str)
privkey_file.close()

pubkey_file = open(f"./{hostname}.pub", "wb")
pubkey_file.write(pubkey_str)
pubkey_file.close()






