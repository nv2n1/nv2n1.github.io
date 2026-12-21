---
title: "strdupa(3)"
name: "strdupa"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strdupa/"
description: "strdupa – string duplicate using-alloca"
---

<p>strdupa – string duplicate using-alloca</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE  /* See feature_test_macros(7) */
#include &lt;string.h&gt;
char *strdupa(const char *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>strdupa</b>() is similar to <b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3), but uses <b><a href="/docs/linux/man/3-alloca/">alloca</a></b>(3) to allocate the buffer.</p>
<p>It is equivalent to</p>

<pre>strcpy(alloca(strlen(s) + 1), s)
</pre><h2>RETURN VALUE</h2>
<p>On success, this macro returns a pointer to the duplicated string.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strdupa ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>GNU.</p> <h2>CAVEATS</h2>
<p>See <b><a href="/docs/linux/man/3-alloca/">alloca</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-alloca/">alloca</a></b>(3), <b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3)</p>
