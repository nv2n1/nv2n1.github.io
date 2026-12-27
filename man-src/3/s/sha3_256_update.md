---
title: "SHA3_256_Update(3)"
name: "sha3_256_update"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sha3_256_update/"
description: "SHA3 – NIST FIPS PUB 202: SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions"
---

<p><code>SHA3</code> – NIST FIPS PUB 202: SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions</p> <h2>LIBRARY</h2>
<p>Message Digest (MD4, MD5, etc.) Support Library (libmd, -lmd)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sha3.h&gt;
void
SHA3_224_Init(SHA3_224_CTX *ctx);
void
SHA3_224_Update(SHA3_224_CTX *ctx, const uint8_t *buf, size_t len);
void
SHA3_224_Final(uint8_t digest[SHA3_224_DIGEST_LENGTH], SHA3_224_CTX *ctx);
void
SHA3_256_Init(SHA3_256_CTX *ctx);
void
SHA3_256_Update(SHA3_256_CTX *ctx, const uint8_t *buf, size_t len);
void
SHA3_256_Final(uint8_t digest[SHA3_256_DIGEST_LENGTH], SHA3_256_CTX *ctx);
void
SHA3_384_Init(SHA3_384_CTX *ctx);
void
SHA3_384_Update(SHA3_384_CTX *ctx, const uint8_t *buf, size_t len);
void
SHA3_384_Final(uint8_t digest[SHA3_384_DIGEST_LENGTH], SHA3_384_CTX *ctx);
void
SHA3_512_Init(SHA3_512_CTX *ctx);
void
SHA3_512_Update(SHA3_512_CTX *ctx, const uint8_t *buf, size_t len);
void
SHA3_512_Final(uint8_t digest[SHA3_512_DIGEST_LENGTH], SHA3_512_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>SHA3</code> functions implement the cryptographic hash functions of the NIST SHA-3 standard, FIPS PUB 202. The <code>SHA3</code> functions compress an arbitrary-length message m into short fixed-length octet strings SHA3-224(m), SHA3-256(m), etc., called a cryptographic digest or hash.</p>
<p>Before using the <code>SHA3</code> functions, applications should first call SHA3_Selftest(3) and confirm that it succeeded.</p>
<p>Only the <code>SHA3_256</code> functions are specified in detail; the <code>SHA3_224</code>, <code>SHA3_384</code>, and <code>SHA3_512</code> functions are exactly analogous.</p>
<p>The caller must allocate memory for a <var>SHA3_256_CTX</var> object to hold the state of a SHA3-256 hash computation over a message. <var>SHA3_256_CTX</var> objects are slightly over 200 bytes, and may be copied or relocated in memory.</p>
<dl> 
<dt><code>SHA3_256_Init</code>(<var>ctx</var>)</dt> 
<dd>Initialize a SHA3-256 context. Must be done before any other operations on <var>ctx</var>.</dd> 
<dt><code>SHA3_256_Update</code>(<var>ctx</var>, <var>data</var>, <var>len</var>)</dt> 
<dd>Append <var>len</var> octets at <var>data</var> to the message.</dd> 
<dt><code>SHA3_256_Final</code>(<var>digest</var>, <var>ctx</var>)</dt> 
<dd>Store at <var>digest</var> the 32-octet SHA3-256 hash of the message obtained by concatenating all prior inputs to <code>SHA3_256_Update</code>() on <var>ctx</var>. <p>Subsequent use of <var>ctx</var> is not allowed, unless it is reinitialized with <code>SHA3_256_Init</code>().</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>SHA3_Selftest(3), shake(3)</p> <h2>STANDARDS</h2>
<p><cite>National Institute of Standards and Technology, SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions, August 2015, FIPS PUB 202.</cite></p> <h2>AUTHORS</h2>
<p>Taylor R Campbell ⟨campbell+sha3@mumble.net⟩</p>
