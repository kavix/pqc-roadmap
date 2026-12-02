Here is Roadmap to who new to PQC, build it up in four stages, and each stage should leave you with something working.

## Stage 1: Learn the minimum theory

- **Why PQC exists:** a large quantum computer could break RSA and ECDSA (Shor's algorithm). Attackers can also record encrypted traffic now and decrypt it later.
- **Two kinds of algorithm, both standardized by NIST in 2024:**
  - **Key exchange (KEM):** ML-KEM, formerly Kyber.
  - **Signatures:** ML-DSA, formerly Dilithium, and SLH-DSA. Your project uses these, because image signing is a signature problem.
- **Hybrid:** you sign with a classical algorithm (Ed25519) and a PQC algorithm (ML-DSA) together, and the signature is valid only if both verify. This is the core of your "agility" topic.
- **Crypto agility:** being able to swap algorithms without rewriting everything.

Resources:
- Cloudflare's blog posts on post-quantum cryptography are the easiest introduction.
- The NIST FIPS 204 summary covers ML-DSA. Skim it, don't read it all.
- The Open Quantum Safe (OQS) project docs.

## Stage 2: Make PQC work on your machine (1 day)

Install `liboqs-python` and sign something:

```bash
python -m venv venv && source venv/bin/activate
pip install liboqs-python
```

```python
import oqs

msg = b"hello pqc"
with oqs.Signature("ML-DSA-65") as signer:
    public_key = signer.generate_keypair()
    signature = signer.sign(msg)

with oqs.Signature("ML-DSA-65") as verifier:
    print(verifier.verify(msg, signature, public_key))  # True

print(len(public_key), len(signature))  # compare with Ed25519
```

The main thing to notice is size. An ML-DSA-65 signature is about 3.3 KB, while Ed25519 is 64 bytes. That size difference is a real engineering problem in Kubernetes (annotations, registries, admission requests), and it will be a good finding for your literature review.

(If `pip install` struggles, you may need to build liboqs first. Tell me the error and I'll help.)

## Stage 3: Build the hybrid signer (1 week)

Write a small CLI, in Go since you already use it, that:

1. Takes a file (later, an image digest).
2. Signs it with both Ed25519 and ML-DSA.
3. Writes one JSON signature bundle containing an algorithm list, both signatures, and both public key IDs.
4. Has a `verify` command that requires both to pass.

For Go, use Cloudflare's **CIRCL** library, which includes ML-DSA. The algorithm list in the bundle is what gives you agility: the verifier reads which algorithms were used instead of hardcoding them.

## Stage 4: Connect it to Kubernetes (2-3 weeks)

This is where it ties into your DevSecOps/GitOps work:

1. In CI (Jenkins), build an image, then sign its digest with your hybrid signer.
2. Store the signature bundle as an OCI artifact next to the image, or as an annotation.
3. Write a **validating admission webhook** that rejects pods whose image has no valid hybrid signature.
4. Deploy it to a local `kind` cluster with ArgoCD managing the deployment.
5. Test attacks: an unsigned image, a tampered image, and a signature where only the classical half is valid.

## Final step: Benchmarks

Measure signature size, sign/verify time, and admission latency for Ed25519, ML-DSA, and hybrid. Put the numbers in a table in your write-up. A comparison like this is what makes a literature review stand out.

## Where to start today

1. Read one Cloudflare PQC intro post (30 minutes).
2. Run the Python snippet above.
3. Print the key and signature sizes and compare them with Ed25519.

Once Stage 2 works, tell me and we'll build the Go hybrid signer step by step. If you'd rather start with a different PQC project, such as a ML-KEM key exchange demo, I can outline that instead.