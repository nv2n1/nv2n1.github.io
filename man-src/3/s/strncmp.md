---
title: "strncmp(3)"
name: "strncmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strncmp/"
description: "strncmp – nonstrings compare"
---

<p>strncmp – nonstrings compare</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
int strncmp(const char s1[], const char s2[], size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strncmp</b>() function is similar to <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3), except it compares only the first (at most) <i>n</i> bytes of <i>s1</i> and <i>s2</i>.</p>
<p>It is equivalent to</p>

<pre>memcmp(s1, s2, MIN(MIN(strnlen(s1,n),strnlen(s2,n))+1, n))
</pre><h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/3-memcmp/">memcmp</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strncmp ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>EXAMPLES</h2>
<p>The program below can be used to demonstrate the operation of <b>strncmp</b>().</p>

<pre>$<b> ./strncmp ABC AB 3</b>;
&lt;strn1&gt; is greater than &lt;strn2&gt; (67)
$<b> ./strncmp ABC AB 2</b>;
&lt;strn1&gt; and &lt;str2&gt; are equal in the first 2 bytes
</pre><h3>Program source</h3>

<pre>// strncmp.c
// Licensed under GNU General Public License v2 or later.
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
int
main(int argc, char *argv[])
{
    int res;
    if (argc != 4) {
        fprintf(stderr, &quot;Usage: %s &lt;strn1&gt; &lt;strn2&gt; &lt;n&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    res = strncmp(argv[1], argv[2], atoi(argv[3]));
    if (res == 0) {
        printf(&quot;&lt;strn1&gt; and &lt;strn2&gt; are equal&quot;);
        printf(&quot; in the first %d bytes\n&quot;, atoi(argv[3]));
        printf(&quot;\n&quot;);
    } else if (res &lt; 0) {
        printf(&quot;&lt;strn1&gt; is less than &lt;strn2&gt; (%d)\n&quot;, res);
    } else {
        printf(&quot;&lt;strn1&gt; is greater than &lt;strn2&gt; (%d)\n&quot;, res);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head), <b><a href="/docs/linux/man/3-memcmp/">memcmp</a></b>(3), <b><a href="/docs/linux/man/3-strncasecmp/">strncasecmp</a></b>(3), <b><a href="/docs/linux/man/3-wcsncmp/">wcsncmp</a></b>(3)</p>
