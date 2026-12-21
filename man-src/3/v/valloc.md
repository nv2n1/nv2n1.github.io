---
title: "valloc(3)"
name: "valloc"
section: "3"
letter: "v"
url: "/docs/linux/man/3-valloc/"
description: "valloc – page-aligned memory allocation"
---

<p>valloc – page-aligned memory allocation</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
[[deprecated]] void *valloc(size_t size);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>valloc():</p><pre><code>    Since glibc 2.12:
        (_XOPEN_SOURCE &gt;= 500) &amp;&amp; !(_POSIX_C_SOURCE &gt;= 200112L)
            || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
            || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE
    Before glibc 2.12:
        _BSD_SOURCE || _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p><b>valloc</b>() allocates <i>size</i> bytes and returns a pointer to the allocated memory. The memory address will be a multiple of the page size.</p>
<p>It is equivalent to <i>memalign(sysconf(_SC_PAGESIZE),size)</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>valloc ()</td> <td>Thread safety</td> <td>MT-Unsafe init</td> </tr>
</table> <h2>VERSIONS</h2>
<p>According to SUSv2, <b>valloc</b>() is declared in <i>&lt;stdlib.h&gt;</i>. glibc declares it in <i>&lt;malloc.h&gt;</i>, and also in <i>&lt;stdlib.h&gt;</i> if suitable feature test macros are defined (see above).</p> <h2>STANDARDS</h2>
<p>BSD, GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.0. 3.0BSD. Documented as obsolete in 4.3BSD, and as legacy in SUSv2.</p> <h2>CAVEATS</h2>
<p>See <b><a href="/docs/linux/man/3-memalign/">memalign</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memalign/">memalign</a></b>(3)</p>
