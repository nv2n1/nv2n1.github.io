---
title: "SHAKE128_Update(3)"
name: "shake128_update"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shake128_update/"
description: "SHAKE – NIST FIPS PUB 202: SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions"
---

<p><code>SHAKE</code> – NIST FIPS PUB 202: SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions</p> <h2>LIBRARY</h2>
<p>Message Digest (MD4, MD5, etc.) Support Library (libmd, -lmd)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sha3.h&gt;
void
SHAKE128_Init(SHAKE128_CTX *ctx);
void
SHAKE128_Update(SHAKE128_CTX *ctx, const uint8_t *buf, size_t len);
void
SHAKE128_Final(uint8_t *output[], size_t outlen, SHAKE128_CTX *ctx);
void
SHAKE256_Init(SHAKE256_CTX *ctx);
void
SHAKE256_Update(SHAKE256_CTX *ctx, const uint8_t *buf, size_t len);
void
SHAKE256_Final(uint8_t *output[], size_t outlen, SHAKE256_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>SHAKE</code> functions implement the extendable-output functions of the NIST SHA-3 standard, FIPS PUB 202. The <code>SHAKE</code> functions absorb an arbitrary-length message m and yield an arbitrary-length output SHAKE128(m) or SHAKE256(m), truncated to a specified number of octets.</p>
<p>Before using the <code>SHAKE</code> functions, applications should first call SHA3_Selftest(3) and confirm that it succeeded.</p>
<p>Only the <code>SHAKE128</code> functions are specified in detail; the <code>SHAKE256</code> functions are analogous.</p>
<p>The caller must allocate memory for a <var>SHAKE128_CTX</var> object to hold the state of a SHAKE128 computation over a message. <var>SHAKE128_CTX</var> objects may be copied or relocated in memory.</p>
<dl> 
<dt><code>SHAKE128_Init</code>(<var>ctx</var>)</dt> 
<dd>Initialize a SHAKE128 context. Must be done before any other operations on <var>ctx</var>.</dd> 
<dt><code>SHAKE128_Update</code>(<var>ctx</var>, <var>data</var>, <var>len</var>)</dt> 
<dd>Append <var>len</var> octets at <var>data</var> to the message.</dd> 
<dt><code>SHAKE128_Final</code>(<var>output</var>, <var>outlen</var>, <var>ctx</var>)</dt> 
<dd>Store at <var>output</var> the first <var>outlen</var> octets of the SHAKE128 output for the message obtained by concatenating all prior inputs to <code>SHAKE128_Update</code>() on <var>ctx</var>. <p>Subsequent use of <var>ctx</var> is not allowed, unless it is reinitialized with <code>SHAKE128_Init</code>().</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>sha3(3), SHA3_Selftest(3)</p> <h2>STANDARDS</h2>
<p><cite>National Institute of Standards and Technology, SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions, August 2015, FIPS PUB 202.</cite></p> <h2>AUTHORS</h2>
<p>Taylor R Campbell ⟨campbell+sha3@mumble.net⟩</p>
