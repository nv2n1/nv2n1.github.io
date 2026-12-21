---

title: "iswpunct(3)"
name: "iswpunct"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iswpunct/"
description: "iswpunct – test for punctuation or symbolic wide character"
---

<p>iswpunct – test for punctuation or symbolic wide character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wctype.h&gt;
int iswpunct(wint_t wc);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>iswpunct</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-ispunct/">ispunct</a></b>(3) function. It tests whether <i>wc</i> is a wide character belonging to the wide-character class &quot;punct&quot;.</p>
<p>The wide-character class &quot;punct&quot; is a subclass of the wide-character class &quot;graph&quot;, and therefore also a subclass of the wide-character class &quot;print&quot;.</p>
<p>The wide-character class &quot;punct&quot; is disjoint from the wide-character class &quot;alnum&quot; and therefore also disjoint from its subclasses &quot;alpha&quot;, &quot;upper&quot;, &quot;lower&quot;, &quot;digit&quot;, &quot;xdigit&quot;.</p>
<p>Being a subclass of the wide-character class &quot;print&quot;, the wide-character class &quot;punct&quot; is disjoint from the wide-character class &quot;cntrl&quot;.</p>
<p>Being a subclass of the wide-character class &quot;graph&quot;, the wide-character class &quot;punct&quot; is disjoint from the wide-character class &quot;space&quot; and its subclass &quot;blank&quot;.</p> <h2>RETURN VALUE</h2>
<p>The <b>iswpunct</b>() function returns nonzero if <i>wc</i> is a wide-character belonging to the wide-character class &quot;punct&quot;. Otherwise, it returns zero.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>iswpunct ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>iswpunct</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>This function's name is a misnomer when dealing with Unicode characters, because the wide-character class &quot;punct&quot; contains both punctuation characters and symbol (math, currency, etc.) characters.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ispunct/">ispunct</a></b>(3), <b><a href="/docs/linux/man/3-iswctype/">iswctype</a></b>(3)</p>
