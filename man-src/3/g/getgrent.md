---

title: "getgrent(3)"
name: "getgrent"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getgrent/"
description: "getgrent, setgrent, endgrent – get group file entry"
---

<p>getgrent, setgrent, endgrent – get group file entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;grp.h&gt;
struct group *getgrent(void);
void setgrent(void);
void endgrent(void);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>setgrent():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>getgrent(), endgrent():</p><pre><code>    Since glibc 2.22:
        _XOPEN_SOURCE &gt;= 500 || _DEFAULT_SOURCE
    glibc 2.21 and earlier
        _XOPEN_SOURCE &gt;= 500
            || /* Since glibc 2.12: */ _POSIX_C_SOURCE &gt;= 200809L
            || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getgrent</b>() function returns a pointer to a structure containing the broken-out fields of a record in the group database (e.g., the local group file <i>/etc/group</i>, NIS, and LDAP). The first time <b>getgrent</b>() is called, it returns the first entry; thereafter, it returns successive entries.</p>
<p>The <b>setgrent</b>() function rewinds to the beginning of the group database, to allow repeated scans.</p>
<p>The <b>endgrent</b>() function is used to close the group database after all processing has been performed.</p>
<p>The <i>group</i> structure is defined in <i>&lt;grp.h&gt;</i> as follows:</p>

<pre>struct group {
    char   *gr_name;        /* group name */
    char   *gr_passwd;      /* group password */
    gid_t   gr_gid;         /* group ID */
    char  **gr_mem;         /* NULL-terminated array of pointers
                               to names of group members */
};
</pre><p>For more information about the fields of this structure, see <b><a href="/docs/linux/man/5-group/">group</a></b>(5).</p> <h2>RETURN VALUE</h2>
<p>The <b>getgrent</b>() function returns a pointer to a <i>group</i> structure, or NULL if there are no more entries or an error occurs.</p>
<p>Upon error, <i>errno</i> may be set. If one wants to check <i>errno</i> after the call, it should be set to zero before the call.</p>
<p>The return value may point to a static area, and may be overwritten by subsequent calls to <b>getgrent</b>(), <b><a href="/docs/linux/man/3-getgrgid/">getgrgid</a></b>(3), or <b><a href="/docs/linux/man/3-getgrnam/">getgrnam</a></b>(3). (Do not pass the returned pointer to <b><a href="/docs/linux/man/3-free/">free</a></b>(3).)</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The service was temporarily unavailable; try again later. For NSS backends in glibc this indicates a temporary error talking to the backend. The error may correct itself; retrying later is suggested.</dd> 
<dt><b>EINTR</b></dt> 
<dd>A signal was caught; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EIO</b></dt> 
<dd>I/O error.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A necessary input file cannot be found. For NSS backends in glibc this indicates the backend is not correctly configured.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to allocate <i>group</i> structure.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>Insufficient buffer space supplied.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/group</i></dt> 
<dd>local group database file</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getgrent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:grent race:grentbuf locale</td> </tr> <tr> <td>setgrent (), endgrent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:grent locale</td> </tr>
</table>
<p>In the above table, <i>grent</i> in <i>race:grent</i> signifies that if any of the functions <b>setgrent</b>(), <b>getgrent</b>(), or <b>endgrent</b>() are used in parallel in different threads of a program, then data races could occur.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fgetgrent/">fgetgrent</a></b>(3), <b><a href="/docs/linux/man/3-getgrent_r/">getgrent_r</a></b>(3), <b><a href="/docs/linux/man/3-getgrgid/">getgrgid</a></b>(3), <b><a href="/docs/linux/man/3-getgrnam/">getgrnam</a></b>(3), <b><a href="/docs/linux/man/3-getgrouplist/">getgrouplist</a></b>(3), <b><a href="/docs/linux/man/3-putgrent/">putgrent</a></b>(3), <b><a href="/docs/linux/man/5-group/">group</a></b>(5)</p>
