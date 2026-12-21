---

title: "fgetgrent(3)"
name: "fgetgrent"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fgetgrent/"
description: "fgetgrent – get group file entry"
---

<p>fgetgrent – get group file entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;grp.h&gt;
struct group *fgetgrent(FILE *stream);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fgetgrent():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fgetgrent</b>() function returns a pointer to a structure containing the group information from the file referred to by <i>stream</i>. The first time it is called it returns the first entry; thereafter, it returns successive entries. The file referred to by <i>stream</i> must have the same format as <i>/etc/group</i> (see <b><a href="/docs/linux/man/5-group/">group</a></b>(5)).</p>
<p>The <i>group</i> structure is defined in <i>&lt;grp.h&gt;</i> as follows:</p>

<pre>struct group {
    char   *gr_name;        /* group name */
    char   *gr_passwd;      /* group password */
    gid_t   gr_gid;         /* group ID */
    char  **gr_mem;         /* NULL-terminated array of pointers
                               to names of group members */
};
</pre><h2>RETURN VALUE</h2>
<p>The <b>fgetgrent</b>() function returns a pointer to a <i>group</i> structure, or NULL if there are no more entries or an error occurs. In the event of an error, <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to allocate <i>group</i> structure.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fgetgrent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:fgetgrent</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SVr4.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-endgrent/">endgrent</a></b>(3), <b><a href="/docs/linux/man/3-fgetgrent_r/">fgetgrent_r</a></b>(3), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3), <b><a href="/docs/linux/man/3-getgrgid/">getgrgid</a></b>(3), <b><a href="/docs/linux/man/3-getgrnam/">getgrnam</a></b>(3), <b><a href="/docs/linux/man/3-putgrent/">putgrent</a></b>(3), <b><a href="/docs/linux/man/3-setgrent/">setgrent</a></b>(3), <b><a href="/docs/linux/man/5-group/">group</a></b>(5)</p>
