---
title: "stpcpy(3)"
name: "stpcpy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stpcpy/"
description: "stpcpy – string return-offset-pointer copy"
---

<p>stpcpy – string return-offset-pointer copy</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
char *stpcpy(char *restrict dst, const char *restrict src);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>stpcpy():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>stpcpy</b>() is similar to <b><a href="/docs/linux/man/3-strcpy/">strcpy</a></b>(3), but returns a pointer to the terminating null byte in <i>dst</i>.</p>
<p>It is equivalent to all of the following expressions:</p>

<pre>memset(mempcpy(dst, src, strlen(src)), '\0', 1);
strcpy(mempcpy(dst, src, strlen(src)), &quot;&quot;);
strcpy(dst, src) + strlen(src)
</pre><h2>RETURN VALUE</h2>
<p>This function returns a pointer to the terminating null byte of the copied string.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>stpcpy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2008.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;err.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
int
main(void)
{
    char    *p;
    char    *buf1;
    size_t  len, size;
    size = strlen(&quot;Hello &quot;) + strlen(&quot;world&quot;) + strlen(&quot;!&quot;) + 1;
    buf1 = malloc(sizeof(*buf1) * size);
    if (buf1 == NULL)
        err(EXIT_FAILURE, &quot;malloc()&quot;);
    p = buf1;
    p = stpcpy(p, &quot;Hello &quot;);
    p = stpcpy(p, &quot;world&quot;);
    p = stpcpy(p, &quot;!&quot;);
    len = p - buf1;
    printf(&quot;[len = %zu]: &quot;, len);
    puts(buf1);  // &quot;Hello world!&quot;
    free(buf1);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strcpy/">strcpy</a></b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-wcpcpy/">wcpcpy</a></b>(3), <b>string_copying</b>(7)</p>
