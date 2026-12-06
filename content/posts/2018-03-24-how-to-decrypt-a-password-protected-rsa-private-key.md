---
title: "Decrypting Password-Protected RSA Private Keys"
date: 2018-03-24 11:46:04 +0000
modified: 2026-05-17 16:50:39 +0000
author: "Eric Ma"
authors: [zma]
layout: post
categories: [cryptography-keys]
canonical: /how-to-decrypt-a-password-protected-rsa-private-key/
url: /how-to-decrypt-a-password-protected-rsa-private-key/
---

When you have a password-protected RSA private key (indicated by the `Proc-Type: 4,ENCRYPTED` header), you’ll need to decrypt it before using it with most applications. The `openssl` command handles this straightforwardly.

## Basic decryption

Use `openssl rsa` to decrypt the key:

``` bash
openssl rsa -in encrypted_key.pem -out decrypted_key.pem
```

You’ll be prompted to enter the password for the private key. Once authenticated, the decrypted key is written to the output file.

A practical example:

``` bash
openssl rsa -in ssl.key -out mykey.pem
```

This decrypts `ssl.key` and saves it as `mykey.pem`.

## Non-interactive decryption

If you need to automate this (in scripts or deployments), you can pass the password directly:

``` bash
openssl rsa -in encrypted_key.pem -out decrypted_key.pem -passin pass:your_password
```

For passwords stored in a file:

``` bash
openssl rsa -in encrypted_key.pem -out decrypted_key.pem -passin file:/path/to/password_file
```

Or from stdin:

``` bash
echo "your_password" | openssl rsa -in encrypted_key.pem -out decrypted_key.pem -passin stdin
```

## Verifying the decrypted key

Check that decryption worked correctly by examining the key:

``` bash
openssl rsa -in decrypted_key.pem -text -noout
```

The output should display the key components (modulus, exponents, etc.) without an `ENCRYPTED` header.

## Important security considerations

- **File permissions**: After decryption, set restrictive permissions on the decrypted key file:

  ``` bash
  chmod 600 decrypted_key.pem
  ```

- **Avoid storing unencrypted keys**: Decrypting to disk creates a security risk. If possible, decrypt in memory during application startup or use a key management system (e.g., HashiCorp Vault, AWS Secrets Manager, or systemd environment files with proper permissions).

- **Use modern key formats**: Consider converting to PKCS#8 format, which is more flexible:

  ``` bash
  openssl pkcs8 -topk8 -in encrypted_key.pem -out decrypted_key.p8 -nocrypt
  ```

## Handling different key formats

If your key is already in PKCS#8 format (header shows `BEGIN ENCRYPTED PRIVATE KEY`), the same `openssl rsa` command works, but you can also use:

``` bash
openssl pkey -in encrypted_key.pem -out decrypted_key.pem
```

The `pkey` command is more generic and handles both traditional RSA and modern key formats. For generating keys in either format, see [Generating RSA Key Pairs with OpenSSL](/how-to-generate-a-pair-of-rsa-private-and-public-key-in-linux/).

## Troubleshooting

- **“bad decrypt” error**: The password is incorrect. Verify you’re using the right credentials.
- **“unable to load Private Key”**: The file format might not be recognized. Check the header and ensure it’s a valid PEM-encoded key.
- **Permission denied**: Ensure the encrypted key file is readable by your user.
