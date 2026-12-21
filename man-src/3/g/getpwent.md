---

title: "getpwent(3)"
name: "getpwent"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getpwent/"
description: "getpwent, setpwent, endpwent – get password file entry"
---

<p>getpwent, setpwent, endpwent – get password file entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;pwd.h&gt;
struct passwd *getpwent(void);
void setpwent(void);
void endpwent(void);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getpwent(), setpwent(), endpwent():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getpwent</b>() function returns a pointer to a structure containing the broken-out fields of a record from the password database (e.g., the local password file <i>/etc/passwd</i>, NIS, and LDAP). The first time <b>getpwent</b>() is called, it returns the first entry; thereafter, it returns successive entries.</p>
<p>The <b>setpwent</b>() function rewinds to the beginning of the password database.</p>
<p>The <b>endpwent</b>() function is used to close the password database after all processing has been performed.</p>
<p>The <i>passwd</i> structure is defined in <i>&lt;pwd.h&gt;</i> as follows:</p>

<pre>struct passwd {
    char   *pw_name;       /* username */
    char   *pw_passwd;     /* user password */
    uid_t   pw_uid;        /* user ID */
    gid_t   pw_gid;        /* group ID */
    char   *pw_gecos;      /* user information */
    char   *pw_dir;        /* home directory */
    char   *pw_shell;      /* shell program */
};
</pre><p>When <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5) passwords are enabled (which is default on many GNU/Linux installations) the content of <i>pw_passwd</i> is usually not very useful. In such a case most passwords are stored in a separate file.</p>
<p>The variable <i>pw_shell</i> may be empty, in which case the system will execute the default shell (<b>/bin/sh</b>) for the user.</p>
<p>For more information about the fields of this structure, see <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5).</p> <h2>RETURN VALUE</h2>
<p>The <b>getpwent</b>() function returns a pointer to a <i>passwd</i> structure, or NULL if there are no more entries or an error occurred. If an error occurs, <i>errno</i> is set to indicate the error. If one wants to check <i>errno</i> after the call, it should be set to zero before the call.</p>
<p>The return value may point to a static area, and may be overwritten by subsequent calls to <b>getpwent</b>(), <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3), or <b><a href="/docs/linux/man/3-getpwuid/">getpwuid</a></b>(3). (Do not pass the returned pointer to <b><a href="/docs/linux/man/3-free/">free</a></b>(3).)</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINTR</b></dt> 
<dd>A signal was caught; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EIO</b></dt> 
<dd>I/O error.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to allocate <i>passwd</i> structure.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>Insufficient buffer space supplied.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/passwd</i></dt> 
<dd>local password database file</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getpwent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:pwent race:pwentbuf locale</td> </tr> <tr> <td>setpwent (), endpwent ()</td> <td>Thread safety</td> <td>MT-Unsafe race:pwent locale</td> </tr>
</table>
<p>In the above table, <i>pwent</i> in <i>race:pwent</i> signifies that if any of the functions <b>setpwent</b>(), <b>getpwent</b>(), or <b>endpwent</b>() are used in parallel in different threads of a program, then data races could occur.</p> <h2>VERSIONS</h2>
<p>The <i>pw_gecos</i> field is not specified in POSIX, but is present on most implementations.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fgetpwent/">fgetpwent</a></b>(3), <b><a href="/docs/linux/man/3-getpw/">getpw</a></b>(3), <b><a href="/docs/linux/man/3-getpwent_r/">getpwent_r</a></b>(3), <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3), <b><a href="/docs/linux/man/3-getpwuid/">getpwuid</a></b>(3), <b><a href="/docs/linux/man/3-putpwent/">putpwent</a></b>(3), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)</p>
