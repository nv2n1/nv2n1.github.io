---

title: "ffsll(3)"
name: "ffsll"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffsll/"
description: "ffs, ffsl, ffsll – find first bit set in a word"
---

<p>ffs, ffsl, ffsll – find first bit set in a word</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;strings.h&gt;
int ffs(int i);
int ffsl(long i);
int ffsll(long long i);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>ffs():</p><pre><code>    Since glibc 2.12:
        _XOPEN_SOURCE &gt;= 700
            || ! (_POSIX_C_SOURCE &gt;= 200809L)
            || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
            || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE
    Before glibc 2.12:
        none</code></pre><p>ffsl(), ffsll():</p><pre><code>    Since glibc 2.27:
        _DEFAULT_SOURCE
    Before glibc 2.27:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ffs</b>() function returns the position of the first (least significant) bit set in the word <i>i</i>. The least significant bit is position 1 and the most significant position is, for example, 32 or 64. The functions <b>ffsll</b>() and <b>ffsl</b>() do the same but take arguments of possibly different size.</p> <h2>RETURN VALUE</h2>
<p>These functions return the position of the first bit set, or 0 if no bits are set in <i>i</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ffs (), ffsl (), ffsll ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>ffs</b>()</dt> 
<dd>POSIX.1-2001, POSIX.1-2008, 4.3BSD.</dd> 
<dt><b>ffsl</b>()</dt> 
 
<dt><b>ffsll</b>()</dt> 
<dd>GNU.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memchr/">memchr</a></b>(3)</p>
