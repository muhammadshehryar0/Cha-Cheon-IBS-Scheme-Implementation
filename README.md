# Cha-Cheon Identity-Based Signature (IBS) Scheme Implementation

## Project Overview

This repository contains a complete Python implementation of the **Cha-Cheon Identity-Based Signature (IBS) scheme**, a foundational cryptographic protocol published at PKC 2003 by J.C. Cha and J.H. Cheon. This implementation uses the **Charm-Crypto framework** with **SS512 Type-1 pairing** to demonstrate how identity-based cryptography eliminates the need for traditional Public Key Infrastructure (PKI) certificate management.

In identity-based cryptography, **a user's identity string (email, phone number, or any unique identifier) serves directly as their public key**. This revolutionary approach removes the complexity of certificate authorities, making IBS ideal for cloud computing, IoT device authentication, and large-scale distributed systems where traditional PKI deployment is impractical.

## Key Features

- Complete IBS Implementation covering all four phases (Setup, Extract, Sign, Verify)
- Certificate-Free Authentication eliminating PKI infrastructure requirements
- Identity as Public Key enabling verification using only identity strings
- SS512 Type-1 Pairing for efficient symmetric pairings
- Charm-Crypto Framework leveraging high-performance cryptographic primitives
- Clean Python Implementation with readable code 

## Cryptographic Foundation

### Mathematical Building Blocks

The implementation is built on Type-1 (Symmetric) bilinear pairing using the SS512 supersingular elliptic curve. Two hash functions are employed: H1 maps identities to points on the curve G1, while H2 maps messages and signature components to scalar values in ZR.

### The Cha-Cheon Scheme

The scheme operates in four distinct phases:

**Setup Phase**: The Private Key Generator (PKG) initializes the entire system by generating a master secret key and publishing system public parameters. The master secret is kept secure while the public parameters are made available to all users.

**Extraction Phase**: When a user needs a private key, they provide their identity to the PKG. The PKG hashes this identity to a point on the curve and multiplies it by the master secret to generate the user's unique private key. This private key is then securely transmitted to the user.

**Signing Phase**: Users sign messages using their identity-based private key. The process involves generating a random value, computing two signature components, and producing a compact signature that binds the message to the identity.

**Verification Phase**: Anyone can verify a signature using only the signer's identity string and the system's public parameters. The verification checks a mathematical equation involving bilinear pairings, confirming the signature's authenticity without requiring certificates.

## Why This Project Matters

### Academic Significance

This implementation demonstrates a research-grade implementation of a PKC 2003 paper, providing practical experience with identity-based cryptography and pairing-based cryptographic protocols. It offers deep insights into certificate-free authentication systems and their real-world applications.

### Practical Applications

The scheme is ideal for cloud computing environments where simplified key management is essential at scale. It enables IoT device authentication without requiring certificate infrastructure, enhances email security through identity-based encryption and signatures, and supports ad-hoc networks where centralized PKI is not feasible.

### Technical Learning

This project provides hands-on experience with the Charm-Crypto framework and modern cryptographic tools. It offers deep understanding of IBS schemes and practical pairing-based cryptography using elliptic curves.

## Cryptographic Principles

### The Verification Equation

The verification equation `e(P, V) = e(P_pub, U + h·Q_ID)` ensures signature correctness through bilinear pairings. The mathematical proof demonstrates that this equation holds when signatures are generated correctly, making forgery computationally infeasible.

## Contact Information

For questions, collaborations, or feedback regarding this implementation, please reach out:

- **Email**: muhammadshehryarqureshi71@gmail.com
- **LinkedIn**: https://www.linkedin.com/in/muhammad-shehryar-qureshi-310242224/
- **GitHub**: https://github.com/muhammadshehryar0 
