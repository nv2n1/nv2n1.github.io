---
title: "wctrans(3)"
name: "wctrans"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wctrans/"
description: "wctrans – wide-character translation mapping"
---

<p>wctrans – wide-character translation mapping</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wctype.h&gt;
wctrans_t wctrans(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>wctrans_t</i> type represents a mapping which can map a wide character to another wide character. Its nature is implementation-dependent, but the special value <i>(wctrans_t) 0</i> denotes an invalid mapping. Nonzero <i>wctrans_t</i> values can be passed to the <b><a href="/docs/linux/man/3-towctrans/">towctrans</a></b>(3) function to actually perform the wide-character mapping.</p>
<p>The <b>wctrans</b>() function returns a mapping, given by its name. The set of valid names depends on the <b>LC_CTYPE</b> category of the current locale, but the following names are valid in all locales.</p>
<dl> 
 
<dd> <table> <tr> <td>&quot;tolower&quot; -</td> <td>realizes the <b><a href="/docs/linux/man/3-tolower/">tolower</a></b>(3) mapping</td> </tr> <tr> <td>&quot;toupper&quot; -</td> <td>realizes the <b><a href="/docs/linux/man/3-toupper/">toupper</a></b>(3) mapping</td> </tr> </table> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>wctrans</b>() function returns a mapping descriptor if the <i>name</i> is valid. Otherwise, it returns <i>(wctrans_t) 0</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wctrans ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>wctrans</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-towctrans/">towctrans</a></b>(3)</p>
