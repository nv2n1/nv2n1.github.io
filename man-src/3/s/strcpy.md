---
title: "strcpy(3)"
name: "strcpy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strcpy/"
description: "strcpy, strcat – string copy/catenate"
---

<p>strcpy, strcat – string copy/catenate</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
char *strcpy(char *restrict dst, const char *restrict src);
char *strcat(char *restrict dst, const char *restrict src);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>strcpy</b>()</dt> 
<dd>This function copies the string pointed to by <i>src</i>, into a string at the buffer pointed to by <i>dst</i>. The programmer is responsible for allocating a destination buffer large enough, that is, <i>strlen(src) + 1</i>.</dd>
<dd>It is equivalent to</dd> 
 
<dd><pre>stpcpy(dst, src), dst
    </pre> </dd></dl>
<dl> 
<dt><b>strcat</b>()</dt> 
<dd>This function catenates the string pointed to by <i>src</i>, after the string pointed to by <i>dst</i> (overwriting its terminating null byte). The programmer is responsible for allocating a destination buffer large enough, that is, <i>strlen(dst) + strlen(src) + 1</i>.</dd>
<dd>It is equivalent to</dd> 
 
<dd><pre>stpcpy(strnul(dst), src), dst
    </pre> </dd></dl> <h2>RETURN VALUE</h2>
<p>These functions return <i>dst</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strcpy (), strcat ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>CAVEATS</h2>
<p>The strings <i>src</i> and <i>dst</i> may not overlap.</p>
<p>If the destination buffer is not large enough, the behavior is undefined. See <b>_FORTIFY_SOURCE</b> in <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7).</p> <h2>EXAMPLES</h2>
<pre>#include &lt;err.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
int
main(void)
{
    char    *buf1;
    size_t  len, size;
    size = strlen(&quot;Hello &quot;) + strlen(&quot;world&quot;) + strlen(&quot;!&quot;) + 1;
    buf1 = malloc(sizeof(*buf1) * size);
    if (buf1 == NULL)
        err(EXIT_FAILURE, &quot;malloc()&quot;);
    strcpy(buf1, &quot;Hello &quot;);
    strcat(buf1, &quot;world&quot;);
    strcat(buf1, &quot;!&quot;);
    len = strlen(buf1);
    printf(&quot;[len = %zu]: &quot;, len);
    puts(buf1);  // &quot;Hello world!&quot;
    free(buf1);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-stpcpy/">stpcpy</a></b>(3), <b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-wcscpy/">wcscpy</a></b>(3), <b>string_copying</b>(7)</p>
