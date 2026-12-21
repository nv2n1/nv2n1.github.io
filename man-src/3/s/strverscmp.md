---
title: "strverscmp(3)"
name: "strverscmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strverscmp/"
description: "strverscmp – strings version compare"
---

<p>strverscmp – strings version compare</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;string.h&gt;
int strverscmp(const char *s1, const char *s2);</code></pre><h2>DESCRIPTION</h2>
<p>For a dataset like <i>jan1</i>, <i>jan2</i>, ..., <i>jan9</i>, <i>jan10</i>, ... sorting it lexicographically yields <i>jan1</i>, <i>jan10</i>, ..., <i>jan2</i>, ..., <i>jan9</i>. The task of <b>strverscmp</b>() is to compare two strings yielding the former order, while <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3) finds only the lexicographic order. This function does not use the locale category <b>LC_COLLATE</b>, so is meant mostly for situations where the strings are expected to be in ASCII. This is different from the ordering produced by <b><a href="/docs/linux/man/1-sort/">sort</a></b>(1) <b>-V</b>.</p>
<p>What this function does is the following. If both strings are equal, return 0. Otherwise, find the position between two bytes with the property that before it both strings are equal, while directly after it there is a difference. Find the largest consecutive digit strings containing (or starting at, or ending at) this position. If one or both of these is empty, then return what <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3) would have returned (numerical ordering of byte values). Otherwise, compare both digit strings numerically, where digit strings with one or more leading zeros are interpreted as if they have a decimal point in front (so that in particular digit strings with more leading zeros come before digit strings with fewer leading zeros). Thus, the ordering is <i>000</i>, <i>00</i>, <i>01</i>, <i>010</i>, <i>09</i>, <i>0</i>, <i>1</i>, <i>9</i>, <i>10</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>strverscmp</b>() function returns an integer less than, equal to, or greater than zero if <i>s1</i> is found, respectively, to be earlier than, equal to, or later than <i>s2</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strverscmp ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>EXAMPLES</h2>
<p>The program below can be used to demonstrate the behavior of <b>strverscmp</b>(). It uses <b>strverscmp</b>() to compare the two strings given as its command-line arguments. An example of its use is the following:</p>

<pre>$<b> ./a.out jan1 jan10</b>;
jan1 &lt; jan10
</pre><h3>Program source</h3>

<pre>#define _GNU_SOURCE
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
int
main(int argc, char *argv[])
{
    int res;
    if (argc != 3) {
        fprintf(stderr, &quot;Usage: %s &lt;string1&gt; &lt;string2&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    res = strverscmp(argv[1], argv[2]);
    printf(&quot;%s %s %s\n&quot;, argv[1],
           (res &lt; 0) ? &quot;&lt;&quot; : (res == 0) ? &quot;==&quot; : &quot;&gt;&quot;, argv[2]);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3)</p>
