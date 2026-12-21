---
title: "strcmp(3)"
name: "strcmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strcmp/"
description: "strcmp – strings compare"
---

<p>strcmp – strings compare</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
int strcmp(const char *s1, const char *s2);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strcmp</b>() function compares the two strings <i>s1</i> and <i>s2</i>, as if by calling <b><a href="/docs/linux/man/3-memcmp/">memcmp</a></b>(3).</p>
<p>It is equivalent to</p>

<pre>memcmp(s1, s2, MIN(strlen(s1),strlen(s2))+1)
</pre><h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/3-memcmp/">memcmp</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strcmp ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>CAVEATS</h2>
<p>The locale is not taken into account (for a locale-aware comparison, see <b><a href="/docs/linux/man/3-strcoll/">strcoll</a></b>(3)).</p> <h2>EXAMPLES</h2>
<p>The program below can be used to demonstrate the operation of <b>strcmp</b>().</p>

<pre>$<b> ./strcmp ABC ABC</b>;
&lt;str1&gt; and &lt;str2&gt; are equal
$<b> ./strcmp ABC AB</b>;      # 'C' is ASCII 67; 'C' - '\0' = 67
&lt;str1&gt; is greater than &lt;str2&gt; (67)
$<b> ./strcmp ABA ABZ</b>;     # 'A' is ASCII 65; 'Z' is ASCII 90
&lt;str1&gt; is less than &lt;str2&gt; (-25)
$<b> ./strcmp ABJ ABC</b>;
&lt;str1&gt; is greater than &lt;str2&gt; (7)
$<b> ./strcmp $'\201' A</b>;   # 0201 - 0101 = 0100 (or 64 decimal)
&lt;str1&gt; is greater than &lt;str2&gt; (64)
</pre><p>The last example uses <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1)-specific syntax to produce a string containing an 8-bit ASCII code; the result demonstrates that the string comparison uses unsigned characters.</p> <h3>Program source</h3>

<pre>// strcmp.c
// Licensed under GNU General Public License v2 or later.
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
int
main(int argc, char *argv[])
{
    int res;
    if (argc != 3) {
        fprintf(stderr, &quot;Usage: %s &lt;str1&gt; &lt;str2&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    res = strcmp(argv[1], argv[2]);
    if (res == 0) {
        printf(&quot;&lt;str1&gt; and &lt;str2&gt; are equal&quot;);
        printf(&quot;\n&quot;);
    } else if (res &lt; 0) {
        printf(&quot;&lt;str1&gt; is less than &lt;str2&gt; (%d)\n&quot;, res);
    } else {
        printf(&quot;&lt;str1&gt; is greater than &lt;str2&gt; (%d)\n&quot;, res);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memcmp/">memcmp</a></b>(3), <b><a href="/docs/linux/man/3-strcasecmp/">strcasecmp</a></b>(3), <b><a href="/docs/linux/man/3-strcoll/">strcoll</a></b>(3), <b>streq</b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-strverscmp/">strverscmp</a></b>(3), <b><a href="/docs/linux/man/3-wcscmp/">wcscmp</a></b>(3)</p>
