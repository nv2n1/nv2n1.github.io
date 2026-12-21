---
title: "putgrent(3)"
name: "putgrent"
section: "3"
letter: "p"
url: "/docs/linux/man/3-putgrent/"
description: "putgrent – write a group database entry to a file"
---

<p>putgrent – write a group database entry to a file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;grp.h&gt;
int putgrent(const struct group *restrict grp, FILE *restrict stream);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>putgrent</b>() function is the counterpart for <b><a href="/docs/linux/man/3-fgetgrent/">fgetgrent</a></b>(3). The function writes the content of the provided <i>struct group</i> into the <i>stream</i>. The list of group members must be NULL-terminated or NULL-initialized.</p>
<p>The <i>struct group</i> is defined as follows:</p>

<pre>struct group {
    char   *gr_name;      /* group name */
    char   *gr_passwd;    /* group password */
    gid_t   gr_gid;       /* group ID */
    char  **gr_mem;       /* group members */
};
</pre><h2>RETURN VALUE</h2>
<p>The function returns zero on success, and a nonzero value on error.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>putgrent ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fgetgrent/">fgetgrent</a></b>(3), <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3), <b><a href="/docs/linux/man/5-group/">group</a></b>(5)</p>
