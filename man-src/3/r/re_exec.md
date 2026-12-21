---
title: "re_exec(3)"
name: "re_exec"
section: "3"
letter: "r"
url: "/docs/linux/man/3-re_exec/"
description: "re_comp, re_exec – BSD regex functions"
---

<p>re_comp, re_exec – BSD regex functions</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _REGEX_RE_COMP
#include &lt;sys/types.h&gt;
#include &lt;regex.h&gt;
[[deprecated]] char *re_comp(const char *regex);
[[deprecated]] int re_exec(const char *string);</code></pre><h2>DESCRIPTION</h2>
<p><b>re_comp</b>() is used to compile the null-terminated regular expression pointed to by <i>regex</i>. The compiled pattern occupies a static area, the pattern buffer, which is overwritten by subsequent use of <b>re_comp</b>(). If <i>regex</i> is NULL, no operation is performed and the pattern buffer's contents are not altered.</p>
<p><b>re_exec</b>() is used to assess whether the null-terminated string pointed to by <i>string</i> matches the previously compiled <i>regex</i>.</p> <h2>RETURN VALUE</h2>
<p><b>re_comp</b>() returns NULL on successful compilation of <i>regex</i> otherwise it returns a pointer to an appropriate error message.</p>
<p><b>re_exec</b>() returns 1 for a successful match, zero for failure.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>re_comp (), re_exec ()</td> <td>Thread safety</td> <td>MT-Unsafe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD.</p>
<p>These functions are obsolete; the functions documented in <b><a href="/docs/linux/man/3-regcomp/">regcomp</a></b>(3) should be used instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-regcomp/">regcomp</a></b>(3), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7), GNU regex manual</p>
