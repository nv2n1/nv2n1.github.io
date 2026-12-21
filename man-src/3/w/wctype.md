---
title: "wctype(3)"
name: "wctype"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wctype/"
description: "wctype – wide-character classification"
---

<p>wctype – wide-character classification</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wctype.h&gt;
wctype_t wctype(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>wctype_t</i> type represents a property which a wide character may or may not have. In other words, it represents a class of wide characters. This type's nature is implementation-dependent, but the special value <i>(wctype_t) 0</i> denotes an invalid property. Nonzero <i>wctype_t</i> values can be passed to the <b><a href="/docs/linux/man/3-iswctype/">iswctype</a></b>(3) function to actually test whether a given wide character has the property.</p>
<p>The <b>wctype</b>() function returns a property, given by its name. The set of valid names depends on the <b>LC_CTYPE</b> category of the current locale, but the following names are valid in all locales.</p>
<dl> 
 
<dd> <table> <tr> <td>&quot;alnum&quot; -</td> <td>realizes the <b><a href="/docs/linux/man/3-isalnum/">isalnum</a></b>(3) classification function</td> </tr> <tr> <td>&quot;alpha&quot; -</td> <td>realizes the <b><a href="/docs/linux/man/3-isalpha/">isalpha</a></b>(3) classification function</td> </tr> <tr> <td>&quot;blank&quot; -</td> <td>realizes the <b><a href="/docs/linux/man/3-isblank/">isblank</a></b>(3) classification function</td> </tr> <tr> <td>&quot;cntrl&quot; -</td> <td>realizes the <b><a href="/docs/linux/man/3-iscntrl/">iscntrl</a></b>(3) classification function</td> </tr> <tr> <td>&quot;digit&quot; -</td> <td>realizes the <b><a href="/docs/linux/man/3-isdigit/">isdigit</a></b>(3) classification function</td> </tr> <tr> <td>&quot;graph&quot; -</td> <td>realizes the <b><a href="/docs/linux/man/3-isgraph/">isgraph</a></b>(3) classification function</td> </tr> <tr> <td>&quot;lower&quot; -</td> <td>realizes the <b><a href="/docs/linux/man/3-islower/">islower</a></b>(3) classification function</td> </tr> <tr> <td>&quot;print&quot; -</td> <td>realizes the <b><a href="/docs/linux/man/3-isprint/">isprint</a></b>(3) classification function</td> </tr> <tr> <td>&quot;punct&quot; -</td> <td>realizes the <b><a href="/docs/linux/man/3-ispunct/">ispunct</a></b>(3) classification function</td> </tr> <tr> <td>&quot;space&quot; -</td> <td>realizes the <b><a href="/docs/linux/man/3-isspace/">isspace</a></b>(3) classification function</td> </tr> <tr> <td>&quot;upper&quot; -</td> <td>realizes the <b><a href="/docs/linux/man/3-isupper/">isupper</a></b>(3) classification function</td> </tr> <tr> <td>&quot;xdigit&quot; -</td> <td>realizes the <b><a href="/docs/linux/man/3-isxdigit/">isxdigit</a></b>(3) classification function</td> </tr> </table> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>wctype</b>() function returns a property descriptor if the <i>name</i> is valid. Otherwise, it returns <i>(wctype_t) 0</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wctype ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>wctype</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-iswctype/">iswctype</a></b>(3)</p>
