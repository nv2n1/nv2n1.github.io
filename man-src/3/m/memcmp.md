---

title: "memcmp(3)"
name: "memcmp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcmp/"
description: "memcmp – memory compare"
---

<p>memcmp – memory compare</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
int memcmp(size_t n;
           const void s1[n], const void s2[n], size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>memcmp</b>() function compares the first <i>n</i> bytes (each interpreted as <i>unsigned char</i>) of the memory areas <i>s1</i> and <i>s2</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>memcmp</b>() function returns an integer less than, equal to, or greater than zero if the first <i>n</i> bytes of <i>s1</i> is found, respectively, to be less than, to match, or be greater than the first <i>n</i> bytes of <i>s2</i>.</p>
<p>For a nonzero return value, the sign is determined by the sign of the difference between the first pair of bytes (interpreted as <i>unsigned char</i>) that differ in <i>s1</i> and <i>s2</i>.</p>
<p>If <i>n</i> is zero, the return value is zero.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>memcmp ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>POSIX.1 specifies only that:</p> <p>The sign of a nonzero return value shall be determined by the sign of the difference between the values of the first pair of bytes (both interpreted as type <i>unsigned char</i>) that differ in the strings being compared.</p> <p>In glibc, as in most other implementations, the return value is the arithmetic result of subtracting the last compared byte in <i>s2</i> from the last compared byte in <i>s1</i>. (If the two characters are equal, this difference is 0.)</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>CAVEATS</h2>
<p>Do not use <b>memcmp</b>() to compare confidential data, such as cryptographic secrets, because the CPU time required for the comparison depends on the contents of the addresses compared, this function is subject to timing-based side-channel attacks. In such cases, a function that performs comparisons in deterministic time, depending only on <i>n</i> (the quantity of bytes compared) is required. Some operating systems provide such a function (e.g., NetBSD's <b>consttime_memequal</b>()), but no such function is specified in POSIX. On Linux, you may need to implement such a function yourself.</p> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head), <b>memeq</b>(3), <b><a href="/docs/linux/man/3-wmemcmp/">wmemcmp</a></b>(3)</p>
