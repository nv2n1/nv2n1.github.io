---

title: "getresuid32(2)"
name: "getresuid32"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getresuid32/"
description: "getresuid, getresgid – get real, effective, and saved user/group IDs"
---

<p>getresuid, getresgid – get real, effective, and saved user/group IDs</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;unistd.h&gt;
int getresuid(uid_t *ruid, uid_t *euid, uid_t *suid);
int getresgid(gid_t *rgid, gid_t *egid, gid_t *sgid);</code></pre><h2>DESCRIPTION</h2>
<p><b>getresuid</b>() returns the real UID, the effective UID, and the saved set-user-ID of the calling process, in the arguments <i>ruid</i>, <i>euid</i>, and <i>suid</i>, respectively. <b>getresgid</b>() performs the analogous task for the process's group IDs.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>One of the arguments specified an address outside the calling program's address space.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024 XSI.</p> <h2>HISTORY</h2>
<p>Linux 2.1.44, glibc 2.3.2, POSIX.1-2024 XSI.</p>
<p>The original Linux <b>getresuid</b>() and <b>getresgid</b>() system calls supported only 16-bit user and group IDs. Subsequently, Linux 2.4 added <b>getresuid32</b>() and <b>getresgid32</b>(), supporting 32-bit IDs. The glibc <b>getresuid</b>() and <b>getresgid</b>() wrapper functions transparently deal with the variations across kernel versions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getuid/">getuid</a></b>(2), <b><a href="/docs/linux/man/2-setresuid/">setresuid</a></b>(2), <b><a href="/docs/linux/man/2-setreuid/">setreuid</a></b>(2), <b><a href="/docs/linux/man/2-setuid/">setuid</a></b>(2), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)</p>
