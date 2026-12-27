---
title: "SHA512_256FileChunk(3)"
name: "sha512_256filechunk"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sha512_256filechunk/"
description: "SHA224Init, SHA224Update, SHA224Pad, SHA224Final, SHA224Transform, SHA224End, SHA224File, SHA224FileChunk, SHA224Data, SHA256Init, SHA256Update, SHA256Pad, SHA256Final, SHA256Transform, SHA256End, SHA256File, SHA256FileChunk, SHA256Data, SHA384Init, SHA384Update, SHA384Pad, SHA384Final, SHA384Transform, SHA384End, SHA384File, SHA384FileChunk, SHA384Data, SHA512Init, SHA512Update, SHA512Pad, SHA512Final, SHA512Transform, SHA512End, SHA512File, SHA512FileChunk, SHA512Data, SHA512_256Init, SHA512_256Update, SHA512_256Pad, SHA512_256Final, SHA512_256Transform, SHA512_256End, SHA512_256File, SHA512_256FileChunk, SHA512_256Data – calculate the NIST Secure Hash Standard (version 2)"
---

<p><code>SHA224Init</code>, <code>SHA224Update</code>, <code>SHA224Pad</code>, <code>SHA224Final</code>, <code>SHA224Transform</code>, <code>SHA224End</code>, <code>SHA224File</code>, <code>SHA224FileChunk</code>, <code>SHA224Data</code>, <code>SHA256Init</code>, <code>SHA256Update</code>, <code>SHA256Pad</code>, <code>SHA256Final</code>, <code>SHA256Transform</code>, <code>SHA256End</code>, <code>SHA256File</code>, <code>SHA256FileChunk</code>, <code>SHA256Data</code>, <code>SHA384Init</code>, <code>SHA384Update</code>, <code>SHA384Pad</code>, <code>SHA384Final</code>, <code>SHA384Transform</code>, <code>SHA384End</code>, <code>SHA384File</code>, <code>SHA384FileChunk</code>, <code>SHA384Data</code>, <code>SHA512Init</code>, <code>SHA512Update</code>, <code>SHA512Pad</code>, <code>SHA512Final</code>, <code>SHA512Transform</code>, <code>SHA512End</code>, <code>SHA512File</code>, <code>SHA512FileChunk</code>, <code>SHA512Data</code>, <code>SHA512_256Init</code>, <code>SHA512_256Update</code>, <code>SHA512_256Pad</code>, <code>SHA512_256Final</code>, <code>SHA512_256Transform</code>, <code>SHA512_256End</code>, <code>SHA512_256File</code>, <code>SHA512_256FileChunk</code>, <code>SHA512_256Data</code> – calculate the NIST Secure Hash Standard (version 2)</p> <h2>LIBRARY</h2>
<p>Message Digest (MD4, MD5, etc.) Support Library (libmd, -lmd)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sha2.h&gt;
void
SHA224Init(SHA2_CTX *context);
void
SHA224Update(SHA2_CTX *context, const uint8_t *data, size_t len);
void
SHA224Pad(SHA2_CTX *context);
void
SHA224Final(uint8_t digest[SHA224_DIGEST_LENGTH], SHA2_CTX *context);
void
SHA224Transform(uint32_t state[8], const uint8_t buffer[SHA224_BLOCK_LENGTH]);
char *
SHA224End(SHA2_CTX *context, char *buf);
char *
SHA224File(const char *filename, char *buf);
char *
SHA224FileChunk(const char *filename, char *buf, off_t offset, off_t length);
char *
SHA224Data(const uint8_t *data, size_t len, char *buf);
void
SHA256Init(SHA2_CTX *context);
void
SHA256Update(SHA2_CTX *context, const uint8_t *data, size_t len);
void
SHA256Pad(SHA2_CTX *context);
void
SHA256Final(uint8_t digest[SHA256_DIGEST_LENGTH], SHA2_CTX *context);
void
SHA256Transform(uint32_t state[8], const uint8_t buffer[SHA256_BLOCK_LENGTH]);
char *
SHA256End(SHA2_CTX *context, char *buf);
char *
SHA256File(const char *filename, char *buf);
char *
SHA256FileChunk(const char *filename, char *buf, off_t offset, off_t length);
char *
SHA256Data(const uint8_t *data, size_t len, char *buf);
void
SHA384Init(SHA2_CTX *context);
void
SHA384Update(SHA2_CTX *context, const uint8_t *data, size_t len);
void
SHA384Pad(SHA2_CTX *context);
void
SHA384Final(uint8_t digest[SHA384_DIGEST_LENGTH], SHA2_CTX *context);
void
SHA384Transform(uint64_t state[8], const uint8_t buffer[SHA384_BLOCK_LENGTH]);
char *
SHA384End(SHA2_CTX *context, char *buf);
char *
SHA384File(const char *filename, char *buf);
char *
SHA384FileChunk(const char *filename, char *buf, off_t offset, off_t length);
char *
SHA384Data(const uint8_t *data, size_t len, char *buf);
void
SHA512Init(SHA2_CTX *context);
void
SHA512Update(SHA2_CTX *context, const uint8_t *data, size_t len);
void
SHA512Pad(SHA2_CTX *context);
void
SHA512Final(uint8_t digest[SHA512_DIGEST_LENGTH], SHA2_CTX *context);
void
SHA512Transform(uint64_t state[8], const uint8_t buffer[SHA512_BLOCK_LENGTH]);
char *
SHA512End(SHA2_CTX *context, char *buf);
char *
SHA512File(const char *filename, char *buf);
char *
SHA512FileChunk(const char *filename, char *buf, off_t offset, off_t length);
char *
SHA512Data(const uint8_t *data, size_t len, char *buf);
void
SHA512_256Init(SHA2_CTX *context);
void
SHA512_256Update(SHA2_CTX *context, const uint8_t *data, size_t len);
void
SHA512_256Pad(SHA2_CTX *context);
void
SHA512_256Final(uint8_t digest[SHA512_256_DIGEST_LENGTH], SHA2_CTX *context);
void
SHA512_256Transform(uint64_t state[8], const uint8_t buffer[SHA512_256_BLOCK_LENGTH]);
char *
SHA512_256End(SHA2_CTX *context, char *buf);
char *
SHA512_256File(const char *filename, char *buf);
char *
SHA512_256FileChunk(const char *filename, char *buf, off_t offset, off_t length);
char *
SHA512_256Data(const uint8_t *data, size_t len, char *buf);</code></pre><h2>DESCRIPTION</h2>
<p>The SHA2 functions implement the NIST Secure Hash Standard, FIPS PUB 180-2. The SHA2 functions are used to generate a condensed representation of a message called a message digest, suitable for use as a digital signature. There are four families of functions, with names corresponding to the number of bits in the resulting message digest. The SHA-224 and SHA-256 functions are limited to processing a message of less than 2^64 bits as input. The SHA-384 and SHA-512 functions can process a message of at most 2^128 - 1 bits as input.</p>
<p>The SHA2 functions are considered to be more secure than the SHA1 functions, with which they share a similar interface. The 224, 256, 384, and 512-bit versions of SHA2 share the same interface. SHA512/256, a truncated version of SHA512, is also supported. For brevity, only the 256-bit variants are described below.</p>
<p>The <code>SHA256Init</code>() function initializes a SHA2_CTX <var>context</var> for use with <code>SHA256Update</code>() and <code>SHA256Final</code>(). The <code>SHA256Update</code>() function adds <var>data</var> of length <var>len</var> to the SHA2_CTX specified by <var>context</var>. <code>SHA256Final</code>() is called when all data has been added via <code>SHA256Update</code>() and stores a message digest in the <var>digest</var> parameter.</p>
<p>The <code>SHA256Pad</code>() function can be used to apply padding to the message digest as in <code>SHA256Final</code>(), but the current context can still be used with <code>SHA256Update</code>().</p>
<p>The <code>SHA256Transform</code>() function is used by <code>SHA256Update</code>() to hash 512-bit blocks and forms the core of the algorithm. Most programs should use the interface provided by <code>SHA256Init</code>(), <code>SHA256Update</code>(), and <code>SHA256Final</code>() instead of calling <code>SHA256Transform</code>() directly.</p>
<p>The <code>SHA256End</code>() function is a front end for <code>SHA256Final</code>() which converts the digest into an ASCII representation of the digest in hexadecimal.</p>
<p>The <code>SHA256File</code>() function calculates the digest for a file and returns the result via <code>SHA256End</code>(). If <code>SHA256File</code>() is unable to open the file, a <code>NULL</code> pointer is returned.</p>
<p><code>SHA256FileChunk</code>() behaves like <code>SHA256File</code>() but calculates the digest only for that portion of the file starting at <var>offset</var> and continuing for <var>length</var> bytes or until end of file is reached, whichever comes first. A zero <var>length</var> can be specified to read until end of file. A negative <var>length</var> or <var>offset</var> will be ignored.</p>
<p>The <code>SHA256Data</code>() function calculates the digest of an arbitrary string and returns the result via <code>SHA256End</code>().</p>
<p>For each of the <code>SHA256End</code>(), <code>SHA256File</code>(), <code>SHA256FileChunk</code>(), and <code>SHA256Data</code>() functions the <var>buf</var> parameter should either be a string large enough to hold the resulting digest (e.g. <code>SHA224_DIGEST_STRING_LENGTH</code>, <code>SHA256_DIGEST_STRING_LENGTH</code>, <code>SHA384_DIGEST_STRING_LENGTH</code>, <code>SHA512_DIGEST_STRING_LENGTH</code>, or <code>SHA512_256_DIGEST_STRING_LENGTH</code>, depending on the function being used) or a <code>NULL</code> pointer. In the latter case, space will be dynamically allocated via <a href="/docs/linux/man/3-malloc/">malloc</a>(3) and should be freed using <a href="/docs/linux/man/3-free/">free</a>(3) when it is no longer needed.</p> <h2>EXAMPLES</h2>
<p>The following code fragment will calculate the SHA-256 digest for the string &quot;abc&quot;, which is “0xba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad”.</p> <pre>SHA2_CTX ctx;
uint8_t results[SHA256_DIGEST_LENGTH];
char *buf;
int n;

buf = &quot;abc&quot;;
n = strlen(buf);
SHA256Init(&amp;ctx);
SHA256Update(&amp;ctx, (uint8_t *)buf, n);
SHA256Final(results, &amp;ctx);

/* Print the digest as one long hex value */
printf(&quot;0x&quot;);
for (n = 0; n &lt; SHA256_DIGEST_LENGTH; n++)
	printf(&quot;%02x&quot;, results[n]);
putchar('\n');</pre> <p>Alternately, the helper functions could be used in the following way:</p> <pre>uint8_t output[SHA256_DIGEST_STRING_LENGTH];
char *buf = &quot;abc&quot;;

printf(&quot;0x%s\n&quot;, SHA256Data(buf, strlen(buf), output));</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cksum/">cksum</a>(1), md4(3), md5(3), rmd160(3), sha1(3)</p>
<p><cite>Secure Hash Standard, FIPS PUB 180-2.</cite></p> <h2>HISTORY</h2>
<p>The SHA2 functions appeared in OpenBSD 3.4.</p> <h2>AUTHORS</h2>
<p>This implementation of the SHA functions was written by Aaron D. Gifford.</p>
<p>The <code>SHA256End</code>(), <code>SHA256File</code>(), <code>SHA256FileChunk</code>(), and <code>SHA256Data</code>() helper functions are derived from code written by Poul-Henning Kamp.</p>
