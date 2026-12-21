---

title: "iswblank(3)"
name: "iswblank"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iswblank/"
description: "iswblank – test for whitespace wide character"
---

<p>iswblank – test for whitespace wide character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wctype.h&gt;
int iswblank(wint_t wc);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>iswblank():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>iswblank</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-isblank/">isblank</a></b>(3) function. It tests whether <i>wc</i> is a wide character belonging to the wide-character class &quot;blank&quot;.</p>
<p>The wide-character class &quot;blank&quot; is a subclass of the wide-character class &quot;space&quot;.</p>
<p>Being a subclass of the wide-character class &quot;space&quot;, the wide-character class &quot;blank&quot; is disjoint from the wide-character class &quot;graph&quot; and therefore also disjoint from its subclasses &quot;alnum&quot;, &quot;alpha&quot;, &quot;upper&quot;, &quot;lower&quot;, &quot;digit&quot;, &quot;xdigit&quot;, &quot;punct&quot;.</p>
<p>The wide-character class &quot;blank&quot; always contains at least the space character and the control character '\t'.</p> <h2>RETURN VALUE</h2>
<p>The <b>iswblank</b>() function returns nonzero if <i>wc</i> is a wide character belonging to the wide-character class &quot;blank&quot;. Otherwise, it returns zero.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>iswblank ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The behavior of <b>iswblank</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-isblank/">isblank</a></b>(3), <b><a href="/docs/linux/man/3-iswctype/">iswctype</a></b>(3)</p>
