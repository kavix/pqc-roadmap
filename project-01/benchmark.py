'''
    write a bench.py that times 1,000 sign and
    verify operations for each algorithm and prints a table.
    This is your first benchmark.
    Here's a simple benchmark script that times 1,000 sign and verify operations for both Ed25519 and ML-DSA-65 algorithms, and prints the results in a table format:
'''
import base64
import oqs
import time
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

# bytes
#base64_str = b.decode('utf-8')
time_start = time.time()

msg = base64.b64encode(b'kavindu')

for i in range(10000):
    # Classical
    ed_key = Ed25519PrivateKey.generate()
    ed_sig = ed_key.sign(msg)   
end_time = time.time()
print("Ed25519 sign time for 10000 operations:", end_time - time_start, "seconds")

for i in range(10000):
    # Post-quantum
    with oqs.Signature("ML-DSA-65") as s:
        pq_pub = s.generate_keypair()
        pq_sig = s.sign(msg)
end_time = time.time()
print("ML-DSA-65 sign time for 10000 operations:", end_time - time_start, "seconds")    

'''
Ed25519 sign time for 10000 operations: 0.6218650341033936 seconds
ML-DSA-65 sign time for 10000 operations: 2.880064010620117 seconds
'''