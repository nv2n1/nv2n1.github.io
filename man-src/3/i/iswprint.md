---

title: "iswprint(3)"
name: "iswprint"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iswprint/"
description: "iswprint – test for printing wide character"
---

<p>iswprint – test for printing wide character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wctype.h&gt;
int iswprint(wint_t wc);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>iswprint</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-isprint/">isprint</a></b>(3) function. It tests whether <i>wc</i> is a wide character belonging to the wide-character class &quot;print&quot;.</p>
<p>The wide-character class &quot;print&quot; is disjoint from the wide-character class &quot;cntrl&quot;.</p>
<p>The wide-character class &quot;print&quot; contains the wide-character class &quot;graph&quot;.</p> <h2>RETURN VALUE</h2>
<p>The <b>iswprint</b>() function returns nonzero if <i>wc</i> is a wide character belonging to the wide-character class &quot;print&quot;. Otherwise, it returns zero.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>iswprint ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>iswprint</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-isprint/">isprint</a></b>(3), <b><a href="/docs/linux/man/3-iswctype/">iswctype</a></b>(3)</p>
