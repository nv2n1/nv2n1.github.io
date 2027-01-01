---
title: "CryptX(3)"
name: "cryptx"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cryptx/"
description: "CryptX – Cryptographic toolkit"
---

<p>CryptX – Cryptographic toolkit</p> <h2>SYNOPSIS</h2>
<p>CryptX is the distribution entry point. In normal code, load one of the concrete modules listed below.</p><pre><code> ## one-shot hashing
 use Crypt::Digest qw(digest_data_hex);
 my $sha256 = digest_data_hex('SHA256', 'hello world');
 ## classic AES-CBC encryption with padding
 use Crypt::Mode::CBC;
 my $cbc = Crypt::Mode::CBC-&gt;new('AES');
 my $iv = random_bytes(16); # 16-byte AES block-size IV
 my $cbc_ciphertext = $cbc-&gt;encrypt('hello world', $key, $iv);
 ## authenticated encryption (AEAD) with AES
 use Crypt::AuthEnc::GCM qw(gcm_encrypt_authenticate);
 my $key = random_bytes(32);   # 32-byte AES-256 key
 my $nonce = random_bytes(12); # 12-byte unique nonce
 my ($ciphertext, $tag) = gcm_encrypt_authenticate('AES', $key, $nonce, 'header', 'hello world');
 ## message authentication
 use Crypt::Mac::HMAC qw(hmac_hex);
 my $mac = hmac_hex('SHA256', $key, 'hello world');
 ## secure random data + UUID helpers
 use Crypt::PRNG qw(random_bytes random_string);
 use Crypt::Misc qw(random_v4uuid random_v7uuid);
 my $salt = random_bytes(16);
 my $token = random_string(24);
 my $uuid4 = random_v4uuid();
 my $uuid7 = random_v7uuid();
 ## classic password-based key derivation
 use Crypt::KeyDerivation qw(pbkdf2);
 my $dk = pbkdf2('password', $salt, 100_000, 'SHA256', 32);
 ## bare stream cipher (authenticate separately)
 use Crypt::Stream::ChaCha;
 my $stream = Crypt::Stream::ChaCha-&gt;new($key, $nonce);
 my $stream_ciphertext = $stream-&gt;crypt('hello world');
 ## modern signatures
 use Crypt::PK::Ed25519;
 my $signer = Crypt::PK::Ed25519-&gt;new-&gt;generate_key;
 my $sig = $signer-&gt;sign_message('hello world');
 my $ok = $signer-&gt;verify_message($sig, 'hello world');
 ## key agreement
 use Crypt::PK::X25519;
 my $alice = Crypt::PK::X25519-&gt;new-&gt;generate_key;
 my $bob = Crypt::PK::X25519-&gt;new-&gt;generate_key;
 my $shared_secret = $alice-&gt;shared_secret($bob);</code></pre><h2>DESCRIPTION</h2>
<p>Perl cryptographic modules built on the bundled LibTomCrypt &lt;https://github.com/libtom/libtomcrypt&gt; library. The distribution also includes Math::BigInt::LTM, a Math::BigInt backend built on the bundled LibTomMath &lt;https://www.libtom.net/LibTomMath/&gt; library used internally by LibTomCrypt.</p>
<p>This module mainly serves as the top-level distribution/documentation page. For actual work, use one of the concrete modules listed below.</p> <h3>Algorithm Selection Guide</h3>
<p><i>Authenticated Encryption (AEAD)</i></p>
<p>For new designs, prefer authenticated encryption (AEAD) over bare cipher modes:</p>
<ul> <li><b>ChaCha20-Poly1305</b> (Crypt::AuthEnc::ChaCha20Poly1305) - Fast, constant-time, widely deployed (TLS 1.3, WireGuard, SSH). Use this as the default AEAD choice.</li> <li><b>XChaCha20-Poly1305</b> (Crypt::AuthEnc::XChaCha20Poly1305) - Extended 24-byte nonce variant. Prefer over ChaCha20-Poly1305 when nonces are generated randomly.</li> <li><b>AES-GCM</b> (Crypt::AuthEnc::GCM) - The standard AEAD mode for AES. Hardware-accelerated on modern CPUs. Requires unique nonces; nonce reuse breaks the security entirely.</li> <li><b>AES-SIV</b> (Crypt::AuthEnc::SIV) - Deterministic AEAD, nonce-misuse resistant. Slightly slower but safer when nonce uniqueness cannot be guaranteed.</li> <li><b>AES-GCM-SIV</b> (Crypt::AuthEnc::GCMSIV) - Nonce-misuse-resistant AEAD (RFC 8452). Faster than AES-SIV; pick this when you need GCM-like performance with nonce-reuse safety.</li> <li><b>AES-OCB</b> (Crypt::AuthEnc::OCB) - Very fast single-pass AEAD. Check patent status for your jurisdiction.</li> <li><b>AES-EAX</b> (Crypt::AuthEnc::EAX) - Two-pass AEAD based on CTR+OMAC. No patents, no nonce-length restrictions.</li> <li><b>AES-CCM</b> (Crypt::AuthEnc::CCM) - Used in WiFi (WPA2) and Bluetooth. Requires knowing the plaintext length in advance.</li>
</ul>
<p><i>Cryptographically Secure Randomness and UUIDs</i></p>
<ul> <li><b>Random bytes / strings</b> (Crypt::PRNG) - Use this for salts, keys, nonces, tokens, and any other secret random values. The functional helpers &quot;random_bytes&quot;, &quot;random_bytes_hex&quot;, &quot;random_bytes_b64&quot;, &quot;random_bytes_b64u&quot;, &quot;random_string&quot;, and &quot;random_string_from&quot; cover most use cases. The OO API and the algorithm-specific wrappers (Crypt::PRNG::ChaCha20, Crypt::PRNG::Fortuna, etc.) are mainly for deterministic streams or interoperability with a specific PRNG.</li> <li><b>UUIDs</b> (&quot;random_v4uuid&quot; in Crypt::Misc, &quot;random_v7uuid&quot; in Crypt::Misc) - Use &quot;random_v4uuid&quot; for opaque random identifiers. Use &quot;random_v7uuid&quot; when you want roughly time-ordered identifiers that sort by creation time at millisecond granularity. UUIDs are identifiers, not replacements for secret random bytes.</li>
</ul>
<p><i>Stream Ciphers</i></p>
<p>Stream ciphers encrypt data byte-by-byte without block padding. For most applications prefer an AEAD mode (see above) which bundles encryption with authentication. Use bare stream ciphers only when you handle authentication separately.</p>
<ul> <li><b>ChaCha</b> (Crypt::Stream::ChaCha) - The default stream cipher choice. Same core as ChaCha20-Poly1305 without the built-in MAC.</li> <li><b>XChaCha</b> (Crypt::Stream::XChaCha) - Extended 24-byte nonce variant of ChaCha. Prefer when nonces are generated randomly.</li> <li><b>Salsa20</b> / <b>XSalsa20</b> (Crypt::Stream::Salsa20, Crypt::Stream::XSalsa20) - Predecessor of ChaCha. Prefer ChaCha for new designs; Salsa20 only for interoperability (e.g. NaCl/libsodium).</li> <li><b>RC4</b> (Crypt::Stream::RC4) - <b>Broken; do not use for new designs.</b> Provided for legacy interoperability only.</li> <li><b>Rabbit</b>, <b>Sober128</b>, <b>Sosemanuk</b> (Crypt::Stream::Rabbit, Crypt::Stream::Sober128, Crypt::Stream::Sosemanuk) - Niche ciphers from the eSTREAM portfolio. Use ChaCha unless a specific protocol requires one of these.</li>
</ul>
<p><i>Block Cipher Modes (without authentication)</i></p>
<p>Use these only when authentication is handled separately or not needed:</p>
<ul> <li><b>CTR</b> (Crypt::Mode::CTR) - Turns a block cipher into a stream cipher. Parallelizable.</li> <li><b>CBC</b> (Crypt::Mode::CBC) - Classic mode, needs padding. Prefer CTR or an AEAD mode.</li> <li><b>ECB</b> (Crypt::Mode::ECB) - <b>Insecure for most uses.</b> Each block encrypted independently.</li>
</ul>
<p>The individual Crypt::Cipher::AES, Crypt::Cipher::Twofish, etc. modules implement raw single-block encryption and are rarely used directly. In almost all cases you should use them through an AEAD mode (Crypt::AuthEnc::GCM, Crypt::AuthEnc::CCM) or a block cipher mode (Crypt::Mode::CBC, Crypt::Mode::CTR) instead. When choosing a cipher, <b>AES</b> is the default; it is hardware-accelerated on most modern CPUs.</p>
<p><i>Hash Functions</i></p>
<ul> <li><b>SHA-256</b> / <b>SHA-384</b> / <b>SHA-512</b> (Crypt::Digest::SHA256, etc.) - The default choice for general hashing. Widely supported and well analyzed.</li> <li><b>SHA3-256</b> / <b>SHA3-512</b> (Crypt::Digest::SHA3_256, etc.) - Alternative to SHA-2 with a completely different construction (Keccak sponge).</li> <li><b>BLAKE2b</b> / <b>BLAKE2s</b> (Crypt::Digest::BLAKE2b_256, etc.) - Very fast, especially in software. BLAKE2b for 64-bit platforms, BLAKE2s for 32-bit.</li> <li><b>SHAKE</b> / <b>TurboSHAKE</b> / <b>KangarooTwelve</b> - Extendable-output functions (XOFs). Use when you need variable-length output.</li>
</ul>
<p><i>Checksums</i></p>
<p>Use Crypt::Checksum::CRC32 and Crypt::Checksum::Adler32 only for non-adversarial integrity checks such as accidental corruption detection. They are not cryptographic integrity or authenticity mechanisms. For cryptographic use, prefer Crypt::Digest, Crypt::Mac, or an AEAD mode from Crypt::AuthEnc.</p>
<p><i>Message Authentication Codes</i></p>
<ul> <li><b>HMAC</b> (Crypt::Mac::HMAC) - The standard MAC construction. Works with any hash. Use HMAC-SHA256 as the default.</li> <li><b>Poly1305</b> (Crypt::Mac::Poly1305) - One-time MAC, very fast. Used as part of ChaCha20-Poly1305. Requires a unique key per message.</li> <li><b>BLAKE2b-MAC</b> (Crypt::Mac::BLAKE2b) - Keyed BLAKE2. Faster than HMAC-SHA256 in software.</li> <li><b>CMAC/OMAC</b> (Crypt::Mac::OMAC) - Block-cipher-based MAC. Use when you already have AES but not a hash function.</li>
</ul>
<p><i>Public-Key Cryptography</i></p>
<ul> <li><b>Ed25519</b> (Crypt::PK::Ed25519) - Modern digital signatures. Fast, constant-time, small keys/signatures. The default choice for new signature schemes.</li> <li><b>Ed448</b> (Crypt::PK::Ed448) - Higher security margin than Ed25519 (~224-bit vs ~128-bit).</li> <li><b>X25519</b> (Crypt::PK::X25519) - Elliptic-curve Diffie-Hellman key agreement. The default choice for key exchange.</li> <li><b>X448</b> (Crypt::PK::X448) - Higher security margin than X25519.</li> <li><b>ECDSA</b> (Crypt::PK::ECC) - Widely used (TLS, Bitcoin). Prefer Ed25519 for new designs unless ECDSA is required for interoperability.</li> <li><b>RSA</b> (Crypt::PK::RSA) - Legacy but very widely used. Use 2048-bit keys minimum, 4096-bit preferred. Prefer OAEP for encryption and PSS for signatures.</li> <li><b>DSA</b> (Crypt::PK::DSA) - Legacy. Prefer Ed25519 or ECDSA.</li> <li><b>DH</b> (Crypt::PK::DH) - Classic Diffie-Hellman. Prefer X25519 for new designs.</li>
</ul>
<p><i>Key Derivation / Password hashing</i></p>
<ul> <li><b>HKDF</b> (&quot;hkdf&quot; in Crypt::KeyDerivation) - Extract-then-expand KDF. Use for deriving keys from shared secrets (e.g. after ECDH).</li> <li><b>Argon2</b> (&quot;argon2_pbkdf&quot; in Crypt::KeyDerivation) - Memory-hard password hashing. The recommended choice for password storage.</li> <li><b>Bcrypt</b> (&quot;bcrypt_pbkdf&quot; in Crypt::KeyDerivation) - Use mainly for compatibility with formats and protocols that specifically require bcrypt-based key derivation (for example some OpenSSH workflows). Prefer Argon2 for new password-storage designs.</li> <li><b>Scrypt</b> (&quot;scrypt_pbkdf&quot; in Crypt::KeyDerivation) - Memory-hard KDF. Use Argon2 if available.</li> <li><b>PBKDF2</b> (&quot;pbkdf2&quot; in Crypt::KeyDerivation) - Widely supported but CPU-only hardness. Use Argon2 or Scrypt when possible.</li> <li><b>PBKDF1</b> (&quot;pbkdf1&quot; in Crypt::KeyDerivation, &quot;pbkdf1_openssl&quot; in Crypt::KeyDerivation) - Legacy derivation only. Keep this for interoperability with older formats; do not use it for new designs.</li>
</ul> <h3>Error Handling</h3>
<p>Most CryptX modules report errors by calling &quot;croak&quot; (from Carp). Invalid parameters, unsupported algorithms, wrong key sizes, malformed input, and internal library failures usually croak with a descriptive message. Catch exceptions with &quot;eval&quot; or Try::Tiny.</p>
<p>Some validation-style helpers use a return value instead of croaking. The most important examples are the *_decrypt_verify functions in the authenticated encryption modules &quot;Crypt::AuthEnc::*&quot;. These return &quot;undef&quot; when authentication fails, indicating the ciphertext was tampered with or the wrong key/nonce was used. Some parser/decoder helpers in other modules also return &quot;undef&quot; or false for malformed input, so check the concrete module POD when you need exact failure semantics.</p> <h3>Module Map</h3>
<ul> <li>Top-level family modules <p>Crypt::Cipher, Crypt::Mode, Crypt::AuthEnc, Crypt::Digest, Crypt::Mac, Crypt::Checksum, Crypt::PRNG, Crypt::PK, Crypt::KeyDerivation, Crypt::Misc, Crypt::ASN1</p> </li> <li>Symmetric ciphers <p>Crypt::Cipher::AES, Crypt::Cipher::Anubis, Crypt::Cipher::ARIA, Crypt::Cipher::Blowfish, Crypt::Cipher::Camellia, Crypt::Cipher::CAST5, Crypt::Cipher::DES, Crypt::Cipher::DES_EDE, Crypt::Cipher::IDEA, Crypt::Cipher::KASUMI, Crypt::Cipher::Khazad, Crypt::Cipher::MULTI2, Crypt::Cipher::Noekeon, Crypt::Cipher::RC2, Crypt::Cipher::RC5, Crypt::Cipher::RC6, Crypt::Cipher::SAFERP, Crypt::Cipher::SAFER_K128, Crypt::Cipher::SAFER_K64, Crypt::Cipher::SAFER_SK128, Crypt::Cipher::SAFER_SK64, Crypt::Cipher::SEED, Crypt::Cipher::SM4, Crypt::Cipher::Serpent, Crypt::Cipher::Skipjack, Crypt::Cipher::Twofish, Crypt::Cipher::XTEA</p> </li> <li>Block cipher modes <p>Crypt::Mode::CBC, Crypt::Mode::CFB, Crypt::Mode::CTR, Crypt::Mode::ECB, Crypt::Mode::OFB</p> </li> <li>Stream ciphers <p>Crypt::Stream::RC4, Crypt::Stream::ChaCha, Crypt::Stream::XChaCha, Crypt::Stream::Salsa20, Crypt::Stream::XSalsa20, Crypt::Stream::Sober128, Crypt::Stream::Sosemanuk, Crypt::Stream::Rabbit</p> </li> <li>Authenticated encryption modes <p>Crypt::AuthEnc::CCM, Crypt::AuthEnc::EAX, Crypt::AuthEnc::GCM, Crypt::AuthEnc::GCMSIV, Crypt::AuthEnc::OCB, Crypt::AuthEnc::ChaCha20Poly1305, Crypt::AuthEnc::XChaCha20Poly1305, Crypt::AuthEnc::SIV</p> </li> <li>Hash functions <p>Crypt::Digest::BLAKE2b_160, Crypt::Digest::BLAKE2b_256, Crypt::Digest::BLAKE2b_384, Crypt::Digest::BLAKE2b_512, Crypt::Digest::BLAKE2s_128, Crypt::Digest::BLAKE2s_160, Crypt::Digest::BLAKE2s_224, Crypt::Digest::BLAKE2s_256, Crypt::Digest::CHAES, Crypt::Digest::MD2, Crypt::Digest::MD4, Crypt::Digest::MD5, Crypt::Digest::RIPEMD128, Crypt::Digest::RIPEMD160, Crypt::Digest::RIPEMD256, Crypt::Digest::RIPEMD320, Crypt::Digest::SHA1, Crypt::Digest::SHA224, Crypt::Digest::SHA256, Crypt::Digest::SHA384, Crypt::Digest::SHA512, Crypt::Digest::SHA512_224, Crypt::Digest::SHA512_256, Crypt::Digest::Tiger192, Crypt::Digest::Whirlpool, Crypt::Digest::Keccak224, Crypt::Digest::Keccak256, Crypt::Digest::Keccak384, Crypt::Digest::Keccak512, Crypt::Digest::SHA3_224, Crypt::Digest::SHA3_256, Crypt::Digest::SHA3_384, Crypt::Digest::SHA3_512, Crypt::Digest::SHAKE, Crypt::Digest::TurboSHAKE, Crypt::Digest::KangarooTwelve, Crypt::Digest::SM3</p> </li> <li>Checksums <p>Crypt::Checksum::Adler32, Crypt::Checksum::CRC32</p> </li> <li>Message authentication codes <p>Crypt::Mac::BLAKE2b, Crypt::Mac::BLAKE2s, Crypt::Mac::F9, Crypt::Mac::HMAC, Crypt::Mac::KMAC, Crypt::Mac::OMAC, Crypt::Mac::Pelican, Crypt::Mac::PMAC, Crypt::Mac::XCBC, Crypt::Mac::Poly1305</p> </li> <li>Public-key cryptography <p>Crypt::PK::RSA, Crypt::PK::DSA, Crypt::PK::ECC, Crypt::PK::DH, Crypt::PK::Ed25519, Crypt::PK::X25519, Crypt::PK::Ed448, Crypt::PK::X448</p> </li> <li>Cryptographically secure random number generators <p>Crypt::PRNG::Fortuna, Crypt::PRNG::Yarrow, Crypt::PRNG::RC4, Crypt::PRNG::Sober128, Crypt::PRNG::ChaCha20</p> </li> <li>Key derivation functions <p>Crypt::KeyDerivation</p> </li> <li>ASN.1 parser <p>Crypt::ASN1</p> <p>Use &quot;Crypt::ASN1&quot; only when you need custom ASN.1 / DER parsing or encoding. Most common key and certificate formats are already handled by the PK modules.</p> </li> <li>Miscellaneous helpers <p>Crypt::Misc (base64/base32/base58 codecs, PEM helpers, constant-time compare, UUID generation, octet increment helpers, and related utility functions)</p> </li>
</ul> <h3>Diagnostic Functions</h3>
<p>These low-level functions expose details of the bundled LibTomCrypt build. They are intended for troubleshooting and bug reports, not for regular use.</p>
<p><i>ltc_build_settings</i></p>

<pre> my $str = CryptX::ltc_build_settings();
</pre>
<p>Returns a multi-line string describing every compile-time option that was enabled when the bundled LibTomCrypt library was built (ciphers, hashes, MACs, PK algorithms, compiler flags, etc.).</p>
<p><i>ltc_mp_name</i></p>

<pre> my $name = CryptX::ltc_mp_name();
 # e.g. &quot;LTM&quot; (LibTomMath)
</pre>
<p>Returns the name of the math provider back-end in use.</p>
<p><i>ltc_mp_bits_per_digit</i></p>

<pre> my $bits = CryptX::ltc_mp_bits_per_digit();
 # e.g. 60
</pre>
<p>Returns the number of bits per digit used by the math provider.</p> <h3>Math::BigInt backend</h3>
<p>Part of CryptX is Math::BigInt::LTM, a Math::BigInt backend based on the bundled LibTomMath library. It is separate from the cryptographic APIs above, but it ships in the same distribution and uses the same big-integer engine that LibTomCrypt relies on.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013-2026 DCIT, a.s. &lt;https://www.dcit.cz&gt; / Karel Miko</p>
