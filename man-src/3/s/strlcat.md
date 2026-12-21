---
title: "strlcat(3)"
name: "strlcat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strlcat/"
description: "strlcpy, strlcat – string return-hypothetical-non-truncated-length copy/catenate (with truncation)"
---

<p>strlcpy, strlcat – string return-hypothetical-non-truncated-length copy/catenate (with truncation)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
size_t strlcpy(size_t dsize;
               char dst[restrict dsize], const char *restrict src,
               size_t dsize);
size_t strlcat(size_t dsize;
               char dst[restrict dsize], const char *restrict src,
               size_t dsize);</code></pre><h2>DESCRIPTION</h2>
<p><b>strlcpy</b>() copies the string pointed to by <i>src</i>, into a string at the buffer pointed to by <i>dst</i>.</p>
<p><b>strlcat</b>() catenates the string pointed to by <i>src</i>, after the string pointed to by <i>dst</i> (overwriting its terminating null byte).</p>
<p>For both functions, if the string doesn't fit in the buffer, it is truncated.</p> <h2>RETURN VALUE</h2>
<p>These functions return the total length of the string they tried to create, as if truncation didn't happen.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>OpenBSD 2.4, POSIX.1-2024, glibc 2.38.</p> <h2>BUGS</h2>
<p>These functions are vulnerable to denial of service (DoS) attacks, since they read the entire source string.</p>
<p><b><a href="/docs/linux/man/9-strscpy/">strscpy</a></b>(9) is a better function for copying with truncation, as it doesn't have that issue. It's not provided by libc, so users should write their own implementation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strlcpy/">strlcpy</a></b>(3), <b><a href="/docs/linux/man/3-strcpy/">strcpy</a></b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3)</p>
