---

title: "getpw(3)"
name: "getpw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getpw/"
description: "getpw – reconstruct password line entry"
---

<p>getpw – reconstruct password line entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;sys/types.h&gt;
#include &lt;pwd.h&gt;
[[deprecated]] int getpw(uid_t uid, char *buf);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getpw</b>() function reconstructs the password line entry for the given user ID <i>uid</i> in the buffer <i>buf</i>. The returned buffer contains a line of format</p>

<pre><b>name:passwd:uid:gid:gecos:dir:shell</b>
</pre><p>The <i>passwd</i> structure is defined in <i>&lt;pwd.h&gt;</i> as follows:</p>

<pre>struct passwd {
    char   *pw_name;       /* username */
    char   *pw_passwd;     /* user password */
    uid_t   pw_uid;        /* user ID */
    gid_t   pw_gid;        /* group ID */
    char   *pw_gecos;      /* user information */
    char   *pw_dir;        /* home directory */
    char   *pw_shell;      /* shell program */
};
</pre><p>For more information about the fields of this structure, see <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5).</p> <h2>RETURN VALUE</h2>
<p>The <b>getpw</b>() function returns 0 on success; on error, it returns -1, and <i>errno</i> is set to indicate the error.</p>
<p>If <i>uid</i> is not found in the password database, <b>getpw</b>() returns -1, sets <i>errno</i> to 0, and leaves <i>buf</i> unchanged.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>0</b> or <b>ENOENT</b></dt> 
<dd>No user corresponding to <i>uid</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>buf</i> is NULL.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to allocate <i>passwd</i> structure.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/passwd</i></dt> 
<dd>password database file</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getpw ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SVr2.</p> <h2>BUGS</h2>
<p>The <b>getpw</b>() function is dangerous as it may overflow the provided buffer <i>buf</i>. It is obsoleted by <b><a href="/docs/linux/man/3-getpwuid/">getpwuid</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-endpwent/">endpwent</a></b>(3), <b><a href="/docs/linux/man/3-fgetpwent/">fgetpwent</a></b>(3), <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3), <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3), <b><a href="/docs/linux/man/3-getpwuid/">getpwuid</a></b>(3), <b><a href="/docs/linux/man/3-putpwent/">putpwent</a></b>(3), <b><a href="/docs/linux/man/3-setpwent/">setpwent</a></b>(3), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)</p>
