---

title: "setresuid32(2)"
name: "setresuid32"
section: "2"
letter: "s"
url: "/docs/linux/man/2-setresuid32/"
description: "setresuid, setresgid – set real, effective, and saved user or group ID"
---

<p>setresuid, setresgid – set real, effective, and saved user or group ID</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;unistd.h&gt;
int setresuid(uid_t ruid, uid_t euid, uid_t suid);
int setresgid(gid_t rgid, gid_t egid, gid_t sgid);</code></pre><h2>DESCRIPTION</h2>
<p><b>setresuid</b>() sets the real user ID, the effective user ID, and the saved set-user-ID of the calling process.</p>
<p>An unprivileged process may change its real UID, effective UID, and saved set-user-ID, each to one of: the current real UID, the current effective UID, or the current saved set-user-ID.</p>
<p>A privileged process (on Linux, one having the <b>CAP_SETUID</b> capability) may set its real UID, effective UID, and saved set-user-ID to arbitrary values.</p>
<p>If one of the arguments equals -1, the corresponding value is not changed.</p>
<p>Regardless of what changes are made to the real UID, effective UID, and saved set-user-ID, the filesystem UID is always set to the same value as the (possibly new) effective UID.</p>
<p>Completely analogously, <b>setresgid</b>() sets the real GID, effective GID, and saved set-group-ID of the calling process (and always modifies the filesystem GID to be the same as the effective GID), with the same restrictions for unprivileged processes.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p><i>Note</i>: there are cases where <b>setresuid</b>() can fail even when the caller is UID 0; it is a grave security error to omit checking for a failure return from <b>setresuid</b>().</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The call would change the caller's real UID (i.e., <i>ruid</i> does not match the caller's real UID), but there was a temporary failure allocating the necessary kernel data structures.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd><i>ruid</i> does not match the caller's real UID and this call would bring the number of processes belonging to the real user ID <i>ruid</i> over the caller's <b>RLIMIT_NPROC</b> resource limit. Since Linux 3.1, this error case no longer occurs (but robust applications should check for this error); see the description of <b>EAGAIN</b> in <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>One or more of the target user or group IDs is not valid in this user namespace.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process is not privileged (did not have the necessary capability in its user namespace) and tried to change the IDs to values that are not permitted. For <b>setresuid</b>(), the necessary capability is <b>CAP_SETUID</b>; for <b>setresgid</b>(), it is <b>CAP_SETGID</b>.</dd>
</dl> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>At the kernel level, user IDs and group IDs are a per-thread attribute. However, POSIX requires that all threads in a process share the same credentials. The NPTL threading implementation handles the POSIX requirements by providing wrapper functions for the various system calls that change process UIDs and GIDs. These wrapper functions (including those for <b>setresuid</b>() and <b>setresgid</b>()) employ a signal-based technique to ensure that when one thread changes credentials, all of the other threads in the process also change their credentials. For details, see <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2024. Linux 2.1.44, glibc 2.3.2. HP-UX, FreeBSD.</p>
<p>The original Linux <b>setresuid</b>() and <b>setresgid</b>() system calls supported only 16-bit user and group IDs. Subsequently, Linux 2.4 added <b>setresuid32</b>() and <b>setresgid32</b>(), supporting 32-bit IDs. The glibc <b>setresuid</b>() and <b>setresgid</b>() wrapper functions transparently deal with the variations across kernel versions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getresuid/">getresuid</a></b>(2), <b><a href="/docs/linux/man/2-getuid/">getuid</a></b>(2), <b><a href="/docs/linux/man/2-setfsgid/">setfsgid</a></b>(2), <b><a href="/docs/linux/man/2-setfsuid/">setfsuid</a></b>(2), <b><a href="/docs/linux/man/2-setreuid/">setreuid</a></b>(2), <b><a href="/docs/linux/man/2-setuid/">setuid</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)</p>
