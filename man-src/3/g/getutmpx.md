---

title: "getutmpx(3)"
name: "getutmpx"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getutmpx/"
description: "getutmp, getutmpx – copy utmp structure to utmpx, and vice versa"
---

<p>getutmp, getutmpx – copy utmp structure to utmpx, and vice versa</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;utmpx.h&gt;
void getutmp(const struct utmpx *ux, struct utmp *u);
void getutmpx(const struct utmp *u, struct utmpx *ux);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getutmp</b>() function copies the fields of the <i>utmpx</i> structure pointed to by <i>ux</i> to the corresponding fields of the <i>utmp</i> structure pointed to by <i>u</i>. The <b>getutmpx</b>() function performs the converse operation.</p> <h2>RETURN VALUE</h2>
<p>These functions do not return a value.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getutmp (), getutmpx ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>glibc 2.1.1. Solaris, NetBSD.</p> <h2>NOTES</h2>
<p>These functions exist primarily for compatibility with other systems where the <i>utmp</i> and <i>utmpx</i> structures contain different fields, or the size of corresponding fields differs. On Linux, the two structures contain the same fields, and the fields have the same sizes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-utmpdump/">utmpdump</a></b>(1), <b><a href="/docs/linux/man/3-getutent/">getutent</a></b>(3), <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5)</p>
