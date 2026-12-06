# CBC Padding Oracle Attack

## Overview

A Python implementation of a padding oracle attack against a block cipher operating in Cipher Block Chaining (CBC) mode.

The implementation was developed as part of a cybersecurity lab in INF249 – Advanced Cybersecurity at the University of Bergen.

## Objective

The objective was to recover plaintext without knowledge of the encryption key by exploiting a padding oracle.

## Technologies

- Python 3
- CBC mode
- Cryptographic vulnerability analysis

## Dependencies

The implementation relies on an external oracle executable (`oracle.o`) provided in the original academic lab environment. This executable is not included in the repository.

## Educational purpose

This project demonstrates how weaknesses in cryptographic implementations can compromise confidentiality, even when the underlying cryptographic primitive is secure.