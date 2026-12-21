---

title: "fgetpwent(3)"
name: "fgetpwent"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fgetpwent/"
description: "fgetpwent – get password file entry"
---

<p>fgetpwent – get password file entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;pwd.h&gt;
struct passwd *fgetpwent(FILE *stream);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fgetpwent():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fgetpwent</b>() function returns a pointer to a structure containing the broken out fields of a line in the file <i>stream</i>. The first time it is called it returns the first entry; thereafter, it returns successive entries. The file referred to by <i>stream</i> must have the same format as <i>/etc/passwd</i> (see <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)).</p>
<p>The <i>passwd</i> structure is defined in <i>&lt;pwd.h&gt;</i> as follows:</p>

<pre>struct passwd {
    char   *pw_name;       /* username */
    char   *pw_passwd;     /* user password */
    uid_t   pw_uid;        /* user ID */
    gid_t   pw_gid;        /* group ID */
    char   *pw_gecos;      /* real name */
    char   *pw_dir;        /* home directory */
    char   *pw_shell;      /* shell program */
};
</pre><h2>RETURN VALUE</h2>
<p>The <b>fgetpwent</b>() function returns a pointer to a <i>passwd</i> structure, or NULL if there are no more entries or an error occurs. In the event of an error, <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to allocate <i>passwd</i> structure.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/passwd</i></dt> 
<dd>password database file</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fgetpwent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:fgetpwent</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SVr4.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-endpwent/">endpwent</a></b>(3), <b><a href="/docs/linux/man/3-fgetpwent_r/">fgetpwent_r</a></b>(3), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-getpw/">getpw</a></b>(3), <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3), <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3), <b><a href="/docs/linux/man/3-getpwuid/">getpwuid</a></b>(3), <b><a href="/docs/linux/man/3-putpwent/">putpwent</a></b>(3), <b><a href="/docs/linux/man/3-setpwent/">setpwent</a></b>(3), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)</p>
