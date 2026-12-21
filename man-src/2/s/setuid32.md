---

title: "setuid32(2)"
name: "setuid32"
section: "2"
letter: "s"
url: "/docs/linux/man/2-setuid32/"
description: "setuid – set user identity"
---

<p>setuid – set user identity</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int setuid(uid_t uid);</code></pre><h2>DESCRIPTION</h2>
<p><b>setuid</b>() sets the effective user ID of the calling process. If the calling process is privileged (more precisely: if the process has the <b>CAP_SETUID</b> capability in its user namespace), the real UID and saved set-user-ID are also set.</p>
<p>Under Linux, <b>setuid</b>() is implemented like the POSIX version with the <b>_POSIX_SAVED_IDS</b> feature. This allows a set-user-ID (other than root) program to drop all of its user privileges, do some un-privileged work, and then reengage the original effective user ID in a secure manner.</p>
<p>If the user is root or the program is set-user-ID-root, special care must be taken: <b>setuid</b>() checks the effective user ID of the caller and if it is the superuser, all process-related user ID's are set to <i>uid</i>. After this has occurred, it is impossible for the program to regain root privileges.</p>
<p>Thus, a set-user-ID-root program wishing to temporarily drop root privileges, assume the identity of an unprivileged user, and then regain root privileges afterward cannot use <b>setuid</b>(). You can accomplish this with <b><a href="/docs/linux/man/2-seteuid/">seteuid</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p><i>Note</i>: there are cases where <b>setuid</b>() can fail even when the caller is UID 0; it is a grave security error to omit checking for a failure return from <b>setuid</b>().</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The call would change the caller's real UID (i.e., <i>uid</i> does not match the caller's real UID), but there was a temporary failure allocating the necessary kernel data structures.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd><i>uid</i> does not match the real user ID of the caller and this call would bring the number of processes belonging to the real user ID <i>uid</i> over the caller's <b>RLIMIT_NPROC</b> resource limit. Since Linux 3.1, this error case no longer occurs (but robust applications should check for this error); see the description of <b>EAGAIN</b> in <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The user ID specified in <i>uid</i> is not valid in this user namespace.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The user is not privileged (Linux: does not have the <b>CAP_SETUID</b> capability in its user namespace) and <i>uid</i> does not match the real UID or saved set-user-ID of the calling process.</dd>
</dl> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>At the kernel level, user IDs and group IDs are a per-thread attribute. However, POSIX requires that all threads in a process share the same credentials. The NPTL threading implementation handles the POSIX requirements by providing wrapper functions for the various system calls that change process UIDs and GIDs. These wrapper functions (including the one for <b>setuid</b>()) employ a signal-based technique to ensure that when one thread changes credentials, all of the other threads in the process also change their credentials. For details, see <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4.</p>
<p>Not quite compatible with the 4.4BSD call, which sets all of the real, saved, and effective user IDs.</p>
<p>The original Linux <b>setuid</b>() system call supported only 16-bit user IDs. Subsequently, Linux 2.4 added <b>setuid32</b>() supporting 32-bit IDs. The glibc <b>setuid</b>() wrapper function transparently deals with the variation across kernel versions.</p> <h2>NOTES</h2>
<p>Linux has the concept of the filesystem user ID, normally equal to the effective user ID. The <b>setuid</b>() call also sets the filesystem user ID of the calling process. See <b><a href="/docs/linux/man/2-setfsuid/">setfsuid</a></b>(2).</p>
<p>If <i>uid</i> is different from the old effective UID, the process will be forbidden from leaving core dumps.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getuid/">getuid</a></b>(2), <b><a href="/docs/linux/man/2-seteuid/">seteuid</a></b>(2), <b><a href="/docs/linux/man/2-setfsuid/">setfsuid</a></b>(2), <b><a href="/docs/linux/man/2-setreuid/">setreuid</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)</p>
