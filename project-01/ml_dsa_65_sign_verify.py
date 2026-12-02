import oqs

msg = b"Hello, world!"

with oqs.Signature("ML-DSA-65") as signer:
    pub_key = signer.generate_keypair()
    sign = signer.sign(msg)

with oqs.Signature("ML-DSA-65") as verifier:
    print(verifier.verify(msg,sign,pub_key))

print(len(pub_key), len(sign))


