---

title: "mbsinit(3)"
name: "mbsinit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mbsinit/"
description: "mbsinit – test for initial shift state"
---

<p>mbsinit – test for initial shift state</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
int mbsinit(const mbstate_t *ps);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>mbsinit</b>() tests whether <i>*ps</i> corresponds to an initial shift state.</p> <h2>RETURN VALUE</h2>
<p><b>mbsinit</b>() returns nonzero if <i>*ps</i> is an initial shift state, or if <i>ps</i> is NULL. Otherwise, it returns 0.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mbsinit ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>mbsinit</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>SEE ALSO</h2>
<p><b>mbstate_t</b>(3type), <b><a href="/docs/linux/man/3-mbrlen/">mbrlen</a></b>(3), <b><a href="/docs/linux/man/3-mbrtowc/">mbrtowc</a></b>(3), <b><a href="/docs/linux/man/3-mbsrtowcs/">mbsrtowcs</a></b>(3), <b><a href="/docs/linux/man/3-wcrtomb/">wcrtomb</a></b>(3), <b><a href="/docs/linux/man/3-wcsrtombs/">wcsrtombs</a></b>(3)</p>
