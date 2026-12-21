---

title: "iswupper(3)"
name: "iswupper"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iswupper/"
description: "iswupper – test for uppercase wide character"
---

<p>iswupper – test for uppercase wide character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wctype.h&gt;
int iswupper(wint_t wc);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>iswupper</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-isupper/">isupper</a></b>(3) function. It tests whether <i>wc</i> is a wide character belonging to the wide-character class &quot;upper&quot;.</p>
<p>The wide-character class &quot;upper&quot; is a subclass of the wide-character class &quot;alpha&quot;, and therefore also a subclass of the wide-character class &quot;alnum&quot;, of the wide-character class &quot;graph&quot; and of the wide-character class &quot;print&quot;.</p>
<p>Being a subclass of the wide-character class &quot;print&quot;, the wide-character class &quot;upper&quot; is disjoint from the wide-character class &quot;cntrl&quot;.</p>
<p>Being a subclass of the wide-character class &quot;graph&quot;, the wide-character class &quot;upper&quot; is disjoint from the wide-character class &quot;space&quot; and its subclass &quot;blank&quot;.</p>
<p>Being a subclass of the wide-character class &quot;alnum&quot;, the wide-character class &quot;upper&quot; is disjoint from the wide-character class &quot;punct&quot;.</p>
<p>Being a subclass of the wide-character class &quot;alpha&quot;, the wide-character class &quot;upper&quot; is disjoint from the wide-character class &quot;digit&quot;.</p>
<p>The wide-character class &quot;upper&quot; contains at least those characters <i>wc</i> which are equal to <i>towupper(wc)</i> and different from <i>towlower(wc)</i>.</p>
<p>The wide-character class &quot;upper&quot; always contains at least the letters 'A' to 'Z'.</p> <h2>RETURN VALUE</h2>
<p>The <b>iswupper</b>() function returns nonzero if <i>wc</i> is a wide character belonging to the wide-character class &quot;upper&quot;. Otherwise, it returns zero.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>iswupper ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>iswupper</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>This function is not very appropriate for dealing with Unicode characters, because Unicode knows about three cases: upper, lower, and title case.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-isupper/">isupper</a></b>(3), <b><a href="/docs/linux/man/3-iswctype/">iswctype</a></b>(3), <b><a href="/docs/linux/man/3-towupper/">towupper</a></b>(3)</p>
