---
title: "MurmurHash3_x64_128(3)"
name: "murmurhash3_x64_128"
section: "3"
letter: "m"
url: "/docs/linux/man/3-murmurhash3_x64_128/"
description: "libmurmurhash – non-cryptographic hash functions"
---

<p>libmurmurhash – non-cryptographic hash functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;murmurhash.h&gt;
void lmmh_x86_32(const void *addr, unsigned int len, uint32_t seed, uint32_t out[1]);
void lmmh_x86_128(const void *addr, unsigned int len, uint32_t seed, uint32_t out[4]);
void lmmh_x64_128(const void *addr, unsigned int len, uint32_t seed, uint64_t out[2]);</code></pre><h3>Deprecated API</h3><pre><code>void MurmurHash3_x86_32(const void *data, int len, uint32_t seed, void *out);
void MurmurHash3_x86_128(const void *data, int len, uint32_t seed, void *out);
void MurmurHash3_x64_128(const void *data, int len, uint32_t seed, void *out);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>LibMurmurHash provides the three variants of MurmurHash3 from the original source. The first parameter <i>addr</i> specifies the beginning of the data to be hashed in memory. The second parameter <i>len</i> gives the number of bytes to be hashed. The third parameter <i>seed</i> can be used to compute an alternative hash on the same data. Pass the location of the hash via the <i>out</i> parameter.</dt> 

</dl> <h2>EXAMPLE</h2>
<dl> 
<dt>Compute the hash of <i>length</i> bytes starting from <i>data</i> and print the 32-bit sized hash value.</dt> 

</dl>

<pre>uint32_t hash;
lmmh_x86_32(data, length, 0, &amp;hash);
printf(&quot;%&quot; PRIx32 &quot;&quot;, hash);</pre>
<pre>Do the same, but with a wider hash.</pre>
<pre>uint64_t widehash[2];
lmmh_x64_128(data, length, 0, widehash);
printf(&quot;%&quot; PRIx64 &quot;%&quot; PRIx64 &quot;&quot;, widehash[0], widehash[1]);</pre> <h2>AUTHORS</h2>
<p>MurmurHash was created by Austin Appleby. PMurHash was written by Shane Day. Fabian Klötzl created libmurmurhash. All code is dedicated to the public domain.</p> <h2>BUGS</h2>
<p>The old API is problematic in that a negative length remains unchecked and the output parameter has very specific alignment requirements. Furthermore, the order of bytes in the hash may differ across architectures.</p> <h3>Reporting Bugs</h3>
<p>Please file a bug on GitHub &lt;github.com/kloetzl/libmurmurhash&gt; or send me a mail &lt;fabian-libmurmurhash@kloetzl.info&gt;.</p>
