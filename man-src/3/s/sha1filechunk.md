---
title: "SHA1FileChunk(3)"
name: "sha1filechunk"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sha1filechunk/"
description: "SHA1Init, SHA1Update, SHA1Pad, SHA1Final, SHA1Transform, SHA1End, SHA1File, SHA1FileChunk, SHA1Data – calculate the NIST Secure Hash Algorithm"
---

<p><code>SHA1Init</code>, <code>SHA1Update</code>, <code>SHA1Pad</code>, <code>SHA1Final</code>, <code>SHA1Transform</code>, <code>SHA1End</code>, <code>SHA1File</code>, <code>SHA1FileChunk</code>, <code>SHA1Data</code> – calculate the NIST Secure Hash Algorithm</p> <h2>LIBRARY</h2>
<p>Message Digest (MD4, MD5, etc.) Support Library (libmd, -lmd)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sha1.h&gt;
void
SHA1Init(SHA1_CTX *context);
void
SHA1Update(SHA1_CTX *context, const uint8_t *data, size_t len);
void
SHA1Pad(SHA1_CTX *context);
void
SHA1Final(uint8_t digest[SHA1_DIGEST_LENGTH], SHA1_CTX *context);
void
SHA1Transform(uint32_t state[5], const uint8_t buffer[SHA1_BLOCK_LENGTH]);
char *
SHA1End(SHA1_CTX *context, char *buf);
char *
SHA1File(const char *filename, char *buf);
char *
SHA1FileChunk(const char *filename, char *buf, off_t offset, off_t length);
char *
SHA1Data(const uint8_t *data, size_t len, char *buf);</code></pre><h2>DESCRIPTION</h2>
<p>The SHA1 functions implement the NIST Secure Hash Algorithm (SHA-1), FIPS PUB 180-1. SHA-1 is used to generate a condensed representation of a message called a message digest. The algorithm takes a message less than 2^64 bits as input and produces a 160-bit digest suitable for use as a digital signature.</p>
<p>While the SHA1 functions are considered to be more secure than the md4(3) and md5(3) functions with which they share a similar interface, they are considered insecure as of 2005, and as of 2020 chosen-prefix attacks have become practical, thus these must not be used in cryptographic contexts.</p>
<p>The <code>SHA1Init</code>() function initializes a SHA1_CTX <var>context</var> for use with <code>SHA1Update</code>(), and <code>SHA1Final</code>(). The <code>SHA1Update</code>() function adds <var>data</var> of length <var>len</var> to the SHA1_CTX specified by <var>context</var>. <code>SHA1Final</code>() is called when all data has been added via <code>SHA1Update</code>() and stores a message digest in the <var>digest</var> parameter.</p>
<p>The <code>SHA1Pad</code>() function can be used to apply padding to the message digest as in <code>SHA1Final</code>(), but the current context can still be used with <code>SHA1Update</code>().</p>
<p>The <code>SHA1Transform</code>() function is used by <code>SHA1Update</code>() to hash 512-bit blocks and forms the core of the algorithm. Most programs should use the interface provided by <code>SHA1Init</code>(), <code>SHA1Update</code>() and <code>SHA1Final</code>() instead of calling <code>SHA1Transform</code>() directly.</p>
<p>The <code>SHA1End</code>() function is a front end for <code>SHA1Final</code>() which converts the digest into an ASCII representation of the 160 bit digest in hexadecimal.</p>
<p>The <code>SHA1File</code>() function calculates the digest for a file and returns the result via <code>SHA1End</code>(). If <code>SHA1File</code>() is unable to open the file a NULL pointer is returned.</p>
<p><code>SHA1FileChunk</code>() behaves like <code>SHA1File</code>() but calculates the digest only for that portion of the file starting at <var>offset</var> and continuing for <var>length</var> bytes or until end of file is reached, whichever comes first. A zero <var>length</var> can be specified to read until end of file. A negative <var>length</var> or <var>offset</var> will be ignored.</p>
<p>The <code>SHA1Data</code>() function calculates the digest of an arbitrary string and returns the result via <code>SHA1End</code>().</p>
<p>For each of the <code>SHA1End</code>(), <code>SHA1File</code>(), and <code>SHA1Data</code>() functions the <var>buf</var> parameter should either be a string of at least 41 characters in size or a NULL pointer. In the latter case, space will be dynamically allocated via <a href="/docs/linux/man/3-malloc/">malloc</a>(3) and should be freed using <a href="/docs/linux/man/3-free/">free</a>(3) when it is no longer needed.</p> <h2>EXAMPLES</h2>
<p>The follow code fragment will calculate the digest for the string &quot;abc&quot; which is ``0xa9993e364706816aba3e25717850c26c9cd0d89d''.</p> <pre>SHA1_CTX sha;
uint8_t results[SHA1_DIGEST_LENGTH];
char *buf;
int n;

buf = &quot;abc&quot;;
n = strlen(buf);
SHA1Init(&amp;sha);
SHA1Update(&amp;sha, (uint8_t *)buf, n);
SHA1Final(results, &amp;sha);

/* Print the digest as one long hex value */
printf(&quot;0x&quot;);
for (n = 0; n &lt; SHA1_DIGEST_LENGTH; n++)
	printf(&quot;%02x&quot;, results[n]);
putchar('\n');</pre> <p>Alternately, the helper functions could be used in the following way:</p> <pre>uint8_t output[SHA1_DIGEST_STRING_LENGTH];
char *buf = &quot;abc&quot;;

printf(&quot;0x%s\n&quot;, SHA1Data(buf, strlen(buf), output));</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cksum/">cksum</a>(1), sha1(1), md4(3), md5(3), rmd160(3), sha2(3)</p>
<p><cite>J. Burrows, The Secure Hash Standard, FIPS PUB 180-1.</cite></p>
<p><cite>D. Eastlake and P. Jones, US Secure Hash Algorithm 1, RFC 3174.</cite></p> <h2>HISTORY</h2>
<p>The SHA-1 functions appeared in OpenBSD 2.0.</p> <h2>AUTHORS</h2>
<p>This implementation of SHA-1 was written by Steve Reid.</p>
<p>The <code>SHA1End</code>(), <code>SHA1File</code>(), <code>SHA1FileChunk</code>(), and <code>SHA1Data</code>() helper functions are derived from code written by Poul-Henning Kamp.</p> <h2>CAVEATS</h2>
<p>This implementation of SHA-1 has not been validated by NIST and as such is not in official compliance with the standard.</p>
<p>If a message digest is to be copied to a multi-byte type (ie: an array of five 32-bit integers) it will be necessary to perform byte swapping on little endian machines such as the i386, alpha, and vax.</p>
