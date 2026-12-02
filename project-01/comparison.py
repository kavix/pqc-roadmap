import oqs
import time
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

msg = b"hello pqc"

# Classical
ed_key = Ed25519PrivateKey.generate()
ed_sig = ed_key.sign(msg)

# Post-quantum
with oqs.Signature("ML-DSA-65") as s:
    pq_pub = s.generate_keypair()
    pq_sig = s.sign(msg)

print("Ed25519 sig:", len(ed_sig), "bytes")  
print("ML-DSA-65 sig:", len(pq_sig), "bytes") 

'''
liboqs-python faulthandler is disabled
Ed25519 sig: 64 bytes
ML-DSA-65 sig: 3309 bytes
'''