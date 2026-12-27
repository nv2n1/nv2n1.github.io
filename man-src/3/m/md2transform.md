---
title: "MD2Transform(3)"
name: "md2transform"
section: "3"
letter: "m"
url: "/docs/linux/man/3-md2transform/"
description: "MD2Init, MD2Update, MD2Pad, MD2Final, MD2Transform, MD2End, MD2File, MD2FileChunk, MD2Data – calculate the RSA Data Security, Inc., “MD2” message digest"
---

<p><code>MD2Init</code>, <code>MD2Update</code>, <code>MD2Pad</code>, <code>MD2Final</code>, <code>MD2Transform</code>, <code>MD2End</code>, <code>MD2File</code>, <code>MD2FileChunk</code>, <code>MD2Data</code> – calculate the RSA Data Security, Inc., “MD2” message digest</p> <h2>LIBRARY</h2>
<p>Message Digest (MD4, MD5, etc.) Support Library (libmd, -lmd)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;md2.h&gt;
void
MD2Init(MD2_CTX *context);
void
MD2Update(MD2_CTX *context, const uint8_t *data, size_t len);
void
MD2Pad(MD2_CTX *context);
void
MD2Final(uint8_t digest[MD2_DIGEST_LENGTH], MD2_CTX *context);
void
MD2Transform(uint32_t state[4], uint8_t block[MD2_BLOCK_LENGTH]);
char *
MD2End(MD2_CTX *context, char *buf);
char *
MD2File(const char *filename, char *buf);
char *
MD2FileChunk(const char *filename, char *buf, off_t offset, off_t length);
char *
MD2Data(const uint8_t *data, size_t len, char *buf);</code></pre><h2>DESCRIPTION</h2>
<p>The MD2 functions calculate a 128-bit cryptographic checksum (digest) for any number of input bytes. A cryptographic checksum is a one-way hash-function, that is, you cannot find (except by exhaustive search) the input corresponding to a particular output. This net result is a “fingerprint” of the input-data, which doesn't disclose the actual input.</p>
<p>MD2 is the slowest, MD4 is the fastest and MD5 is somewhere in the middle. MD2 can only be used for Privacy-Enhanced Mail. MD4 has been criticized for being too weak, so MD5 was developed in response as ``MD4 with safety-belts''. MD4 and MD5 have been broken; they should only be used where necessary for backward compatibility. The attacks on both MD4 and MD5 are both in the nature of finding “collisions” - that is, multiple inputs which hash to the same value; it is still unlikely for an attacker to be able to determine the exact original input given a hash value.</p>
<p>The <code>MD2Init</code>(), <code>MD2Update</code>(), and <code>MD2Final</code>() functions are the core functions. Allocate an MD2_CTX, initialize it with <code>MD2Init</code>(), run over the data with <code>MD2Update</code>(), and finally extract the result using <code>MD2Final</code>().</p>
<p>The <code>MD2Pad</code>() function can be used to apply padding to the message digest as in <code>MD2Final</code>(), but the current context can still be used with <code>MD2Update</code>().</p>
<p>The <code>MD2Transform</code>() function is used by <code>MD2Update</code>() to hash 512-bit blocks and forms the core of the algorithm. Most programs should use the interface provided by <code>MD2Init</code>(), <code>MD2Update</code>() and <code>MD2Final</code>() instead of calling <code>MD2Transform</code>() directly.</p>
<p><code>MD2End</code>() is a wrapper for <code>MD2Final</code>() which converts the return value to an MD2_DIGEST_STRING_LENGTH-character (including the terminating '\0') ASCII string which represents the 128 bits in hexadecimal.</p>
<p><code>MD2File</code>() calculates the digest of a file, and uses <code>MD2End</code>() to return the result. If the file cannot be opened, a null pointer is returned.</p>
<p><code>MD2FileChunk</code>() behaves like <code>MD2File</code>() but calculates the digest only for that portion of the file starting at <var>offset</var> and continuing for <var>length</var> bytes or until end of file is reached, whichever comes first. A zero <var>length</var> can be specified to read until end of file. A negative <var>length</var> or <var>offset</var> will be ignored. <code>MD2Data</code>() calculates the digest of a chunk of data in memory, and uses <code>MD2End</code>() to return the result.</p>
<p>When using <code>MD2End</code>(), <code>MD2File</code>(), <code>MD2FileChunk</code>(), or <code>MD2Data</code>(), the <var>buf</var> argument can be a null pointer, in which case the returned string is allocated with <a href="/docs/linux/man/3-malloc/">malloc</a>(3) and subsequently must be explicitly deallocated using <a href="/docs/linux/man/3-free/">free</a>(3) after use. If the <var>buf</var> argument is non-null it must point to at least MD2_DIGEST_STRING_LENGTH characters of buffer space.</p> <h2>SEE ALSO</h2>
<p>md2(3), md4(3), md5(3), rmd160(3), sha1(3), sha2(3)</p>
<p><cite>B. Kaliski, The MD2 Message-Digest Algorithm, RFC 1319.</cite></p>
<p><cite>R. Rivest, The MD4 Message-Digest Algorithm, RFC 1186.</cite></p>
<p><cite>R. Rivest, The MD5 Message-Digest Algorithm, RFC 1321.</cite></p>
<p><cite>RSA Laboratories, Frequently Asked Questions About today's Cryptography, &lt;http://www.rsa.com/rsalabs/faq/&gt;.</cite></p>
<p><cite>H. Dobbertin, Alf Swindles Ann, <i>CryptoBytes</i>, 1(3):5, 1995.</cite></p>
<p><cite>MJ. B. Robshaw, On Recent Results for MD4 and MD5, <i>RSA Laboratories Bulletin</i>, 4, November 12, 1996.</cite></p>
<p><cite>Hans Dobbertin, Cryptanalysis of MD5 Compress.</cite></p> <h2>HISTORY</h2>
<p>These functions appeared in OpenBSD 2.0 and NetBSD 1.3.</p> <h2>AUTHORS</h2>
<p>The original MD2 routines were developed by RSA Data Security, Inc., and published in the above references. This code is derived from a public domain implementation written by Colin Plumb.</p>
<p>The <code>MD2End</code>(), <code>MD2File</code>(), <code>MD2FileChunk</code>(), and <code>MD2Data</code>() helper functions are derived from code written by Poul-Henning Kamp.</p> <h2>BUGS</h2>
<p>Collisions have been found for the full versions of both MD4 and MD5. The use of sha2(3) is recommended instead.</p>
