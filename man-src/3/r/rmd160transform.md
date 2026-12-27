---
title: "RMD160Transform(3)"
name: "rmd160transform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rmd160transform/"
description: "RMD160Init, RMD160Update, RMD160Pad, RMD160Final, RMD160Transform, RMD160End, RMD160File, RMD160FileChunk, RMD160Data – calculate the ``RIPEMD-160'' message digest"
---

<p><code>RMD160Init</code>, <code>RMD160Update</code>, <code>RMD160Pad</code>, <code>RMD160Final</code>, <code>RMD160Transform</code>, <code>RMD160End</code>, <code>RMD160File</code>, <code>RMD160FileChunk</code>, <code>RMD160Data</code> – calculate the ``RIPEMD-160'' message digest</p> <h2>LIBRARY</h2>
<p>Message Digest (MD4, MD5, etc.) Support Library (libmd, -lmd)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;rmd160.h&gt;
void
RMD160Init(RMD160_CTX *context);
void
RMD160Update(RMD160_CTX *context, const uint8_t *data, uint32_t nbytes);
void
RMD160Pad(RMD160_CTX *context);
void
RMD160Final(uint8_t digest[RMD160_DIGEST_LENGTH], RMD160_CTX *context);
void
RMD160Transform(uint32_t state[5], const uint8_t block[RMD160_BLOCK_LENGTH]);
char *
RMD160End(RMD160_CTX *context, char *buf);
char *
RMD160File(const char *filename, char *buf);
char *
RMD160FileChunk(const char *filename, char *buf, off_t offset, off_t length);
char *
RMD160Data(const uint8_t *data, size_t len, char *buf);</code></pre><h2>DESCRIPTION</h2>
<p>The RMD160 functions implement the 160-bit RIPE message digest hash algorithm (RMD-160). RMD-160 is used to generate a condensed representation of a message called a message digest. The algorithm takes a message less than 2^64 bits as input and produces a 160-bit digest suitable for use as a digital signature.</p>
<p>The RMD160 functions are considered to be more secure than the md4(3), md5(3) and sha1(3) functions. All share a similar interface.</p>
<p>The <code>RMD160Init</code>() function initializes a RMD160_CTX <var>context</var> for use with <code>RMD160Update</code>(), and <code>RMD160Final</code>(). The <code>RMD160Update</code>() function adds <var>data</var> of length <var>nbytes</var> to the RMD160_CTX specified by <var>context</var>. <code>RMD160Final</code>() is called when all data has been added via <code>RMD160Update</code>() and stores a message digest in the <var>digest</var> parameter.</p>
<p>The <code>RMD160Pad</code>() function can be used to apply padding to the message digest as in <code>RMD160Final</code>(), but the current context can still be used with <code>RMD160Update</code>().</p>
<p>The <code>RMD160Transform</code>() function is used by <code>RMD160Update</code>() to hash 512-bit blocks and forms the core of the algorithm. Most programs should use the interface provided by <code>RMD160Init</code>(), <code>RMD160Update</code>() and <code>RMD160Final</code>() instead of calling <code>RMD160Transform</code>() directly.</p>
<p>The <code>RMD160End</code>() function is a front end for <code>RMD160Final</code>() which converts the digest into an ASCII representation of the 160 bit digest in hexadecimal.</p>
<p>The <code>RMD160File</code>() function calculates the digest for a file and returns the result via <code>RMD160End</code>(). If <code>RMD160File</code>() is unable to open the file a NULL pointer is returned.</p>
<p><code>RMD160FileChunk</code>() behaves like <code>RMD160File</code>() but calculates the digest only for that portion of the file starting at <var>offset</var> and continuing for <var>length</var> bytes or until end of file is reached, whichever comes first. A zero <var>length</var> can be specified to read until end of file. A negative <var>length</var> or <var>offset</var> will be ignored.</p>
<p>The <code>RMD160Data</code>() function calculates the digest of an arbitrary string and returns the result via <code>RMD160End</code>().</p>
<p>For each of the <code>RMD160End</code>(), <code>RMD160File</code>(), and <code>RMD160Data</code>() functions the <var>buf</var> parameter should either be a string of at least 41 characters in size or a NULL pointer. In the latter case, space will be dynamically allocated via <a href="/docs/linux/man/3-malloc/">malloc</a>(3) and should be freed using <a href="/docs/linux/man/3-free/">free</a>(3) when it is no longer needed.</p> <h2>EXAMPLES</h2>
<p>The follow code fragment will calculate the digest for the string &quot;abc&quot; which is ``0x8eb208f7e05d987a9b044a8e98c6b087f15a0bfc''.</p> <pre>RMD160_CTX rmd;
uint8_t results[RMD160_DIGEST_LENGTH];
char *buf;
int n;

buf = &quot;abc&quot;;
n = strlen(buf);
RMD160Init(&amp;rmd);
RMD160Update(&amp;rmd, (uint8_t *)buf, n);
RMD160Final(results, &amp;rmd);

/* Print the digest as one long hex value */
printf(&quot;0x&quot;);
for (n = 0; n &lt; RMD160_DIGEST_LENGTH; n++)
	printf(&quot;%02x&quot;, results[n]);
putchar('\n');</pre> <p>Alternately, the helper functions could be used in the following way:</p> <pre>RMD160_CTX rmd;
uint8_t output[RMD160_DIGEST_STRING_LENGTH];
char *buf = &quot;abc&quot;;

printf(&quot;0x%s\n&quot;, RMD160Data(buf, strlen(buf), output));</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cksum/">cksum</a>(1), md4(3), md5(3), sha1(3), sha2(3)</p>
<p><cite>H. Dobbertin, A. Bosselaers, B. Preneel, RIPEMD-160, a strengthened version of RIPEMD.</cite></p>
<p><cite>Information technology - Security techniques - Hash-functions - Part 3: Dedicated hash-functions, ISO/IEC 10118-3.</cite></p>
<p><cite>H. Dobbertin, A. Bosselaers, B. Preneel, The RIPEMD-160 cryptographic hash function, <i>Dr. Dobb's Journal</i>, Vol. 22, No. 1, pp. 24-28, January 1997.</cite></p> <h2>HISTORY</h2>
<p>The RMD-160 functions appeared in OpenBSD 2.1.</p> <h2>AUTHORS</h2>
<p>This implementation of RMD-160 was written by Markus Friedl.</p>
<p>The <code>RMD160End</code>(), <code>RMD160File</code>(), <code>RMD160FileChunk</code>(), and <code>RMD160Data</code>() helper functions are derived from code written by Poul-Henning Kamp.</p> <h2>CAVEATS</h2>
<p>If a message digest is to be copied to a multi-byte type (ie: an array of five 32-bit integers) it will be necessary to perform byte swapping on little endian machines such as the i386, alpha, and vax.</p>
