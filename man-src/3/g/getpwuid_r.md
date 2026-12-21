---

title: "getpwuid_r(3)"
name: "getpwuid_r"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getpwuid_r/"
description: "getpwnam, getpwnam_r, getpwuid, getpwuid_r – get password file entry"
---

<p>getpwnam, getpwnam_r, getpwuid, getpwuid_r – get password file entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;pwd.h&gt;
struct passwd *getpwnam(const char *name);
struct passwd *getpwuid(uid_t uid);
int getpwnam_r(size_t size;
               const char *restrict name,
               struct passwd *restrict pwd,
               char buf[restrict size], size_t size,
               struct passwd **restrict result);
int getpwuid_r(size_t size;
               uid_t uid,
               struct passwd *restrict pwd,
               char buf[restrict size], size_t size,
               struct passwd **restrict result);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getpwnam_r(), getpwuid_r():</p><pre><code>    _POSIX_C_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getpwnam</b>() function returns a pointer to a structure containing the broken-out fields of the record in the password database (e.g., the local password file <i>/etc/passwd</i>, NIS, and LDAP) that matches the username <i>name</i>.</p>
<p>The <b>getpwuid</b>() function returns a pointer to a structure containing the broken-out fields of the record in the password database that matches the user ID <i>uid</i>.</p>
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
</pre><p>See <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) for more information about these fields.</p>
<p>The <b>getpwnam_r</b>() and <b>getpwuid_r</b>() functions obtain the same information as <b>getpwnam</b>() and <b>getpwuid</b>(), but store the retrieved <i>passwd</i> structure in the space pointed to by <i>pwd</i>. The string fields pointed to by the members of the <i>passwd</i> structure are stored in the buffer <i>buf</i> of size <i>size</i>. A pointer to the result (in case of success) or NULL (in case no entry was found or an error occurred) is stored in <i>*result</i>.</p>
<p>The call</p>

<pre>sysconf(_SC_GETPW_R_SIZE_MAX)
</pre><p>returns either -1, without changing <i>errno</i>, or an initial suggested size for <i>buf</i>. (If this size is too small, the call fails with <b>ERANGE</b>, in which case the caller can retry with a larger buffer.)</p> <h2>RETURN VALUE</h2>
<p>The <b>getpwnam</b>() and <b>getpwuid</b>() functions return a pointer to a <i>passwd</i> structure, or NULL if the matching entry is not found or an error occurs. If an error occurs, <i>errno</i> is set to indicate the error. If one wants to check <i>errno</i> after the call, it should be set to zero before the call.</p>
<p>The return value may point to a static area, and may be overwritten by subsequent calls to <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3), <b>getpwnam</b>(), or <b>getpwuid</b>(). (Do not pass the returned pointer to <b><a href="/docs/linux/man/3-free/">free</a></b>(3).)</p>
<p>On success, <b>getpwnam_r</b>() and <b>getpwuid_r</b>() return zero, and set <i>*result</i> to <i>pwd</i>. If no matching password record was found, these functions return 0 and store NULL in <i>*result</i>. In case of error, an error number is returned, and NULL is stored in <i>*result</i>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>0</b> or <b>ENOENT</b> or <b>ESRCH</b> or <b>EBADF</b> or <b>EPERM</b> or ...</dt> 
<dd>The given <i>name</i> or <i>uid</i> was not found.</dd> 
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
</dl> <h2>NOTE</h2>
<p>The user password database mostly refers to <i>/etc/passwd</i>. However, with recent systems it also refers to network wide databases using NIS, LDAP and other local files as configured in <i>/etc/nsswitch.conf</i>.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/passwd</i></dt> 
<dd>local password database file</dd> 
<dt><i>/etc/nsswitch.conf</i></dt> 
<dd>System Databases and Name Service Switch configuration file</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getpwnam ()</td> <td>Thread safety</td> <td>MT-Unsafe race:pwnam locale</td> </tr> <tr> <td>getpwuid ()</td> <td>Thread safety</td> <td>MT-Unsafe race:pwuid locale</td> </tr> <tr> <td>getpwnam_r (), getpwuid_r ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The <i>pw_gecos</i> field is not specified in POSIX, but is present on most implementations.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>NOTES</h2>
<p>The formulation given above under &quot;RETURN VALUE&quot; is from POSIX.1-2001. It does not call &quot;not found&quot; an error, and hence does not specify what value <i>errno</i> might have in this situation. But that makes it impossible to recognize errors. One might argue that according to POSIX <i>errno</i> should be left unchanged if an entry is not found. Experiments on various UNIX-like systems show that lots of different values occur in this situation: 0, ENOENT, EBADF, ESRCH, EWOULDBLOCK, EPERM, and probably others.</p>
<p>The <i>pw_dir</i> field contains the name of the initial working directory of the user. Login programs use the value of this field to initialize the <b>HOME</b> environment variable for the login shell. An application that wants to determine its user's home directory should inspect the value of <b>HOME</b> (rather than the value <i>getpwuid(getuid())-&gt;pw_dir</i>) since this allows the user to modify their notion of &quot;the home directory&quot; during a login session. To determine the (initial) home directory of another user, it is necessary to use <i>getpwnam(&quot;username&quot;)-&gt;pw_dir</i> or similar.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>getpwnam_r</b>() to find the full username and user ID for the username supplied as a command-line argument.</p>

<pre>#include &lt;errno.h&gt;
#include &lt;pwd.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    struct passwd pwd;
    struct passwd *result;
    char *buf;
    long bufsize;
    int s;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s username\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    bufsize = sysconf(_SC_GETPW_R_SIZE_MAX);
    if (bufsize == -1)          /* Value was indeterminate */
        bufsize = 16384;        /* Should be more than enough */
    buf = malloc(bufsize);
    if (buf == NULL) {
        perror(&quot;malloc&quot;);
        exit(EXIT_FAILURE);
    }
    s = getpwnam_r(argv[1], &amp;pwd, buf, bufsize, &amp;result);
    if (result == NULL) {
        if (s == 0)
            printf(&quot;Not found\n&quot;);
        else {
            errno = s;
            perror(&quot;getpwnam_r&quot;);
        }
        exit(EXIT_FAILURE);
    }
    printf(&quot;Name: %s; UID: %jd\n&quot;, pwd.pw_gecos,
           (intmax_t) pwd.pw_uid);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-endpwent/">endpwent</a></b>(3), <b><a href="/docs/linux/man/3-fgetpwent/">fgetpwent</a></b>(3), <b><a href="/docs/linux/man/3-getgrnam/">getgrnam</a></b>(3), <b><a href="/docs/linux/man/3-getpw/">getpw</a></b>(3), <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3), <b><a href="/docs/linux/man/3-getspnam/">getspnam</a></b>(3), <b><a href="/docs/linux/man/3-putpwent/">putpwent</a></b>(3), <b><a href="/docs/linux/man/3-setpwent/">setpwent</a></b>(3), <b>nsswitch.conf</b>(5), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)</p>
