---

title: "setgid32(2)"
name: "setgid32"
section: "2"
letter: "s"
url: "/docs/linux/man/2-setgid32/"
description: "setgid – set group identity"
---

<p>setgid – set group identity</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int setgid(gid_t gid);</code></pre><h2>DESCRIPTION</h2>
<p><b>setgid</b>() sets the effective group ID of the calling process. If the calling process is privileged (more precisely: has the <b>CAP_SETGID</b> capability in its user namespace), the real GID and saved set-group-ID are also set.</p>
<p>Under Linux, <b>setgid</b>() is implemented like the POSIX version with the <b>_POSIX_SAVED_IDS</b> feature. This allows a set-group-ID program that is not set-user-ID-root to drop all of its group privileges, do some un-privileged work, and then reengage the original effective group ID in a secure manner.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The group ID specified in <i>gid</i> is not valid in this user namespace.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process is not privileged (does not have the <b>CAP_SETGID</b> capability in its user namespace), and <i>gid</i> does not match the real group ID or saved set-group-ID of the calling process.</dd>
</dl> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>At the kernel level, user IDs and group IDs are a per-thread attribute. However, POSIX requires that all threads in a process share the same credentials. The NPTL threading implementation handles the POSIX requirements by providing wrapper functions for the various system calls that change process UIDs and GIDs. These wrapper functions (including the one for <b>setgid</b>()) employ a signal-based technique to ensure that when one thread changes credentials, all of the other threads in the process also change their credentials. For details, see <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4.</p>
<p>The original Linux <b>setgid</b>() system call supported only 16-bit group IDs. Subsequently, Linux 2.4 added <b>setgid32</b>() supporting 32-bit IDs. The glibc <b>setgid</b>() wrapper function transparently deals with the variation across kernel versions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getgid/">getgid</a></b>(2), <b><a href="/docs/linux/man/2-setegid/">setegid</a></b>(2), <b><a href="/docs/linux/man/2-setregid/">setregid</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)</p>
