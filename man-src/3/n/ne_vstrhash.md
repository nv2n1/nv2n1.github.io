---
title: "ne_vstrhash(3)"
name: "ne_vstrhash"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_vstrhash/"
description: "ne_strhash, ne_vstrhash – string hash interface"
---

<p>ne_strhash, ne_vstrhash – string hash interface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_string.h&gt;
char *ne_strhash(unsigned int flags, ...);
char *ne_vstrhash(unsigned int flags, va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_strhash</b> and <b>ne_vstrhash</b> functions can be used to create hashes. The varargs argument list must be <b>const char *</b> strings followed by a NULL terminator. The <i>flags</i> argument must select exactly one hash algorithm from the list below, which can be optionally bitwise-ORed with one of the formatting option. The hash is calculated for the concatenation of the argument list, without separators.</p> <h3>Hash algorithms</h3>
<p>The following hash algorithms are available:</p>
<p><b>NE_HASH_MD5</b></p>
<p>MD5</p>
<p><b>NE_HASH_SHA1</b></p>
<p>SHA-1</p>
<p><b>NE_HASH_SHA256</b></p>
<p>SHA-256 (SHA-2)</p>
<p><b>NE_HASH_SHA512</b></p>
<p>SHA-512 (SHA-2)</p>
<p><b>NE_HASH_SHA512_256</b></p>
<p>SHA-512/256 (SHA-2)</p> <h3>Formatting options</h3>
<p>By default, the hash is returned as a hexadecimal lower-case character string. The following formatting options are available:</p>
<p><b>NE_HASH_COLON</b></p>
<p>colon-separated hex pairs, e.g. &quot;aa:11:22...&quot;</p>
<p><b>NE_HASH_SPACE</b></p>
<p>space-separated hex pairs, e.g. &quot;aa 11 22...&quot;</p> <h2>RETURN VALUE</h2>
<p>The return value is the ASCII hexadecimal representation of the hash as a malloc-allocated, NUL-terminated string, or NULL if the hash cannot be created. The string length is determined by the hash algorithm (and formatting options used). Support for hash algorithms is specific to the SSL toolkit with which neon is compiled. Some systems will further restrict hash availability at runtime, e.g. due to FIPS mode.</p> <h2>HISTORY</h2>
<p><b>ne_strhash</b> and <b>ne_vstrhash</b> are available in neon 0.32.0 and later.</p>
<p>The <b>NE_HASH_SHA1</b> flag is available in neon 0.37.0 and later.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
