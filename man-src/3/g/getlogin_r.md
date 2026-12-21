---

title: "getlogin_r(3)"
name: "getlogin_r"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getlogin_r/"
description: "getlogin, getlogin_r, cuserid – get username"
---

<p>getlogin, getlogin_r, cuserid – get username</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
char *getlogin(void);
int getlogin_r(size_t bufsize;
               char buf[bufsize], size_t bufsize);
#include &lt;stdio.h&gt;
char *cuserid(char *string);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getlogin_r():</p><pre><code>    _POSIX_C_SOURCE &gt;= 199506L</code></pre><p>cuserid():</p><pre><code>    Since glibc 2.24:
        (_XOPEN_SOURCE &amp;&amp; ! (_POSIX_C_SOURCE &gt;= 200112L)
            || _GNU_SOURCE
    Up to and including glibc 2.23:
        _XOPEN_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>getlogin</b>() returns a pointer to a string containing the name of the user logged in on the controlling terminal of the process, or a null pointer if this information cannot be determined. The string is statically allocated and might be overwritten on subsequent calls to this function or to <b>cuserid</b>().</p>
<p><b>getlogin_r</b>() returns this same username in the array <i>buf</i> of size <i>bufsize</i>.</p>
<p><b>cuserid</b>() returns a pointer to a string containing a username associated with the effective user ID of the process. If <i>string</i> is not a null pointer, it should be an array that can hold at least <b>L_cuserid</b> characters; the string is returned in this array. Otherwise, a pointer to a string in a static area is returned. This string is statically allocated and might be overwritten on subsequent calls to this function or to <b>getlogin</b>().</p>
<p>The macro <b>L_cuserid</b> is an integer constant that indicates how long an array you might need to store a username. <b>L_cuserid</b> is declared in <i>&lt;stdio.h&gt;</i>.</p>
<p>These functions let your program identify positively the user who is running (<b>cuserid</b>()) or the user who logged in this session (<b>getlogin</b>()). (These can differ when set-user-ID programs are involved.)</p>
<p>For most purposes, it is more useful to use the environment variable <b>LOGNAME</b> to find out who the user is. This is more flexible precisely because the user can set <b>LOGNAME</b> arbitrarily.</p> <h2>RETURN VALUE</h2>
<p><b>getlogin</b>() returns a pointer to the username when successful, and NULL on failure, with <i>errno</i> set to indicate the error. <b>getlogin_r</b>() returns 0 when successful, and nonzero on failure.</p> <h2>ERRORS</h2>
<p>POSIX specifies:</p>
<dl> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENXIO</b></dt> 
<dd>The calling process has no controlling terminal.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>(getlogin_r) The length of the username, including the terminating null byte (<b>'\0'</b>), is larger than <i>bufsize</i>.</dd>
</dl>
<p>Linux/glibc also has:</p>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd>There was no corresponding entry in the utmp-file.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to allocate passwd structure.</dd> 
<dt><b>ENOTTY</b></dt> 
<dd>Standard input didn't refer to a terminal. (See BUGS.)</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/passwd</i></dt> 
<dd>password database file</dd> 
<dt><i>/var/run/utmp</i></dt> 
<dd>(traditionally <i>/etc/utmp</i>; some libc versions used <i>/var/adm/utmp</i>)</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getlogin ()</td> <td>Thread safety</td> <td>MT-Unsafe race:getlogin race:utent sig:ALRM timer locale</td> </tr> <tr> <td>getlogin_r ()</td> <td>Thread safety</td> <td>MT-Unsafe race:utent sig:ALRM timer locale</td> </tr> <tr> <td>cuserid ()</td> <td>Thread safety</td> <td>MT-Unsafe race:cuserid/!string locale</td> </tr>
</table>
<p>In the above table, <i>utent</i> in <i>race:utent</i> signifies that if any of the functions <b><a href="/docs/linux/man/3-setutent/">setutent</a></b>(3), <b><a href="/docs/linux/man/3-getutent/">getutent</a></b>(3), or <b><a href="/docs/linux/man/3-endutent/">endutent</a></b>(3) are used in parallel in different threads of a program, then data races could occur. <b>getlogin</b>() and <b>getlogin_r</b>() call those functions, so we use race:utent to remind users.</p> <h2>VERSIONS</h2>
<p>OpenBSD has <b>getlogin</b>() and <b>setlogin</b>(), and a username associated with a session, even if it has no controlling terminal.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>getlogin</b>()</dt> 
 
<dt><b>getlogin_r</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>cuserid</b>()</dt> 
<dd>None.</dd>
</dl> <h2>STANDARDS</h2>
<dl> 
<dt><b>getlogin</b>()</dt> 
 
<dt><b>getlogin_r</b>():</dt> 
<dd>POSIX.1-2001. OpenBSD.</dd> 
<dt><b>cuserid</b>()</dt> 
<dd>System V, POSIX.1-1988. Removed in POSIX.1-1990. SUSv2. Removed in POSIX.1-2001.</dd>
<dd>System V has a <b>cuserid</b>() function which uses the real user ID rather than the effective user ID.</dd></dl> <h2>BUGS</h2>
<p>Unfortunately, it is often rather easy to fool <b>getlogin</b>(). Sometimes it does not work at all, because some program messed up the utmp file. Often, it gives only the first 8 characters of the login name. The user currently logged in on the controlling terminal of our program need not be the user who started it. Avoid <b>getlogin</b>() for security-related purposes.</p>
<p>Note that glibc does not follow the POSIX specification and uses <i>stdin</i> instead of <i>/dev/tty</i>. A bug. (Other recent systems, like SunOS 5.8 and HP-UX 11.11 and FreeBSD 4.8 all return the login name also when <i>stdin</i> is redirected.)</p>
<p>Nobody knows precisely what <b>cuserid</b>() does; avoid it in portable programs. Or avoid it altogether: use <i>getpwuid(geteuid())</i> instead, if that is what you meant. <b>Do not use</b> <b>cuserid</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-logname/">logname</a></b>(1), <b><a href="/docs/linux/man/2-geteuid/">geteuid</a></b>(2), <b><a href="/docs/linux/man/2-getuid/">getuid</a></b>(2), <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5)</p>
