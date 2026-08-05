**Cha-Cheon Identity-Based Signature (IBS) Scheme Implementation**
**Overview**
This repository contains a complete Python implementation of the Cha-Cheon Identity-Based Signature (IBS) scheme , a foundational cryptographic protocol published at PKC 2003 that eliminates the need for traditional Public Key Infrastructure (PKI) certificate management.

In identity-based cryptography, a user's identity string (like an email address) serves directly as their public key . This dramatically simplifies key distribution and verification, making IBS ideal for cloud computing, IoT device authentication, and large-scale distributed systems .

**How It Works**
**The scheme follows four core phases:**

Setup – A trusted authority (PKG) generates master public parameters and a master secret key

Extraction (KeyGeneration) – Users receive a private signing key derived from their identity string

Sign – Users sign messages using their identity-based private key

Verify – Anyone can verify signatures using only the signer's identity and global public parameters 

Technical Implementation
Cryptographic Foundation
Pairing Type: Type-1 (Symmetric) pairing using the SS512 supersingular curve

Library: Charm-Crypto Framework, a Python-based cryptographic prototyping toolkit 
