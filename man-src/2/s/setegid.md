---

title: "setegid(2)"
name: "setegid"
section: "2"
letter: "s"
url: "/docs/linux/man/2-setegid/"
description: "seteuid, setegid – set effective user or group ID"
---

<p>seteuid, setegid – set effective user or group ID</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int seteuid(uid_t euid);
int setegid(gid_t egid);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>seteuid(), setegid():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>seteuid</b>() sets the effective user ID of the calling process. Unprivileged processes may only set the effective user ID to the real user ID, the effective user ID or the saved set-user-ID.</p>
<p>Precisely the same holds for <b>setegid</b>() with &quot;group&quot; instead of &quot;user&quot;.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p><i>Note</i>: there are cases where <b>seteuid</b>() can fail even when the caller is UID 0; it is a grave security error to omit checking for a failure return from <b>seteuid</b>().</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The target user or group ID is not valid in this user namespace.</dd> 
<dt><b>EPERM</b></dt> 
<dd>In the case of <b>seteuid</b>(): the calling process is not privileged (does not have the <b>CAP_SETUID</b> capability in its user namespace) and <i>euid</i> does not match the current real user ID, current effective user ID, or current saved set-user-ID.</dd>
<dd>In the case of <b>setegid</b>(): the calling process is not privileged (does not have the <b>CAP_SETGID</b> capability in its user namespace) and <i>egid</i> does not match the current real group ID, current effective group ID, or current saved set-group-ID.</dd></dl> <h2>VERSIONS</h2>
<p>Setting the effective user (group) ID to the saved set-user-ID (saved set-group-ID) is possible since Linux 1.1.37 (1.1.38). On an arbitrary system one should check <b>_POSIX_SAVED_IDS</b>.</p>
<p>Under glibc 2.0, <b>seteuid(</b><i>euid</i><b>)</b> is equivalent to <b>setreuid(-1,</b><i> euid</i><b>)</b> and hence may change the saved set-user-ID. Under glibc 2.1 and later, it is equivalent to <b>setresuid(-1,</b><i> euid</i><b>, -1)</b> and hence does not change the saved set-user-ID. Analogous remarks hold for <b>setegid</b>(), with the difference that the change in implementation from <b>setregid(-1,</b><i> egid</i><b>)</b> to <b>setresgid(-1,</b><i> egid</i><b>, -1)</b> occurred in glibc 2.2 or 2.3 (depending on the hardware architecture).</p>
<p>According to POSIX.1, <b>seteuid</b>() (<b>setegid</b>()) need not permit <i>euid</i> (<i>egid</i>) to be the same value as the current effective user (group) ID, and some implementations do not permit this.</p> <h3>C library/kernel differences</h3>
<p>On Linux, <b>seteuid</b>() and <b>setegid</b>() are implemented as library functions that call, respectively, <b><a href="/docs/linux/man/2-setresuid/">setresuid</a></b>(2) and <b><a href="/docs/linux/man/2-setresgid/">setresgid</a></b>(2).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-geteuid/">geteuid</a></b>(2), <b><a href="/docs/linux/man/2-setresuid/">setresuid</a></b>(2), <b><a href="/docs/linux/man/2-setreuid/">setreuid</a></b>(2), <b><a href="/docs/linux/man/2-setuid/">setuid</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)</p>
