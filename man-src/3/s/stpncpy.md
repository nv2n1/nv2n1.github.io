---
title: "stpncpy(3)"
name: "stpncpy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stpncpy/"
description: "stpncpy – nonstring return‐offset‐pointer copy"
---

<p>stpncpy – nonstring return‐offset‐pointer copy</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
char *stpncpy(size_t dsize;
              char dst[restrict dsize], const char *restrict src,
              size_t dsize);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>stpncpy():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>This function is equivalent to <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3), but it returns a pointer to one past the last nonnull written character.</p>
<p>It is equivalent to</p>

<pre>memset(mempcpy(dst, src, strnlen(src, dsize)), '\0',
       dsize - strnlen(src, dsize))
</pre><h2>RETURN VALUE</h2>
<p>This function returns a pointer to one past the last non-null character written, that is, <i>dest + strnlen(src, n)</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>stpncpy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 1.07. POSIX.1-2008.</p> <h2>CAVEATS</h2>
<p>See <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head), <b>string_copying</b>(7)</p>
