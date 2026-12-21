---
title: "strndupa(3)"
name: "strndupa"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strndupa/"
description: "strndupa – nonstring duplicate-into-string using-alloca"
---

<p>strndupa – nonstring duplicate-into-string using-alloca</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE  /* See feature_test_macros(7) */
#include &lt;string.h&gt;  // see memory.h(3head)
char *strndupa(size_t n;
              const char strn[n], size_t n);</code></pre><h2>DESCRIPTION</h2>
<p><b>strndupa</b>() is similar to <b><a href="/docs/linux/man/3-strndup/">strndup</a></b>(3), but uses <b><a href="/docs/linux/man/3-alloca/">alloca</a></b>(3) to allocate the buffer.</p>
<p>It is equivalent to</p>

<pre>strncat(strcpy(alloca(n + 1), &quot;&quot;), strn, n)
</pre><h2>RETURN VALUE</h2>
<p>On success, this macro returns a pointer to the duplicated string.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strndupa ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>GNU.</p> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head), <b><a href="/docs/linux/man/3-alloca/">alloca</a></b>(3), <b><a href="/docs/linux/man/3-strndup/">strndup</a></b>(3)</p>
