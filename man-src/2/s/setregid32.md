---

title: "setregid32(2)"
name: "setregid32"
section: "2"
letter: "s"
url: "/docs/linux/man/2-setregid32/"
description: "setreuid, setregid – set real and/or effective user or group ID"
---

<p>setreuid, setregid – set real and/or effective user or group ID</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int setreuid(uid_t ruid, uid_t euid);
int setregid(gid_t rgid, gid_t egid);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>setreuid(), setregid():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>setreuid</b>() sets real and effective user IDs of the calling process.</p>
<p>Supplying a value of -1 for either the real or effective user ID forces the system to leave that ID unchanged.</p>
<p>Unprivileged processes may only set the effective user ID to the real user ID, the effective user ID, or the saved set-user-ID.</p>
<p>Unprivileged users may only set the real user ID to the real user ID or the effective user ID.</p>
<p>If the real user ID is set (i.e., <i>ruid</i> is not -1) or the effective user ID is set to a value not equal to the previous real user ID, the saved set-user-ID will be set to the new effective user ID.</p>
<p>Completely analogously, <b>setregid</b>() sets real and effective group ID's of the calling process, and all of the above holds with &quot;group&quot; instead of &quot;user&quot;.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p><i>Note</i>: there are cases where <b>setreuid</b>() can fail even when the caller is UID 0; it is a grave security error to omit checking for a failure return from <b>setreuid</b>().</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The call would change the caller's real UID (i.e., <i>ruid</i> does not match the caller's real UID), but there was a temporary failure allocating the necessary kernel data structures.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd><i>ruid</i> does not match the caller's real UID and this call would bring the number of processes belonging to the real user ID <i>ruid</i> over the caller's <b>RLIMIT_NPROC</b> resource limit. Since Linux 3.1, this error case no longer occurs (but robust applications should check for this error); see the description of <b>EAGAIN</b> in <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>One or more of the target user or group IDs is not valid in this user namespace.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process is not privileged (on Linux, does not have the necessary capability in its user namespace: <b>CAP_SETUID</b> in the case of <b>setreuid</b>(), or <b>CAP_SETGID</b> in the case of <b>setregid</b>()) and a change other than (i) swapping the effective user (group) ID with the real user (group) ID, or (ii) setting one to the value of the other or (iii) setting the effective user (group) ID to the value of the saved set-user-ID (saved set-group-ID) was specified.</dd>
</dl> <h2>VERSIONS</h2>
<p>POSIX.1 does not specify all of the UID changes that Linux permits for an unprivileged process. For <b>setreuid</b>(), the effective user ID can be made the same as the real user ID or the saved set-user-ID, and it is unspecified whether unprivileged processes may set the real user ID to the real user ID, the effective user ID, or the saved set-user-ID. For <b>setregid</b>(), the real group ID can be changed to the value of the saved set-group-ID, and the effective group ID can be changed to the value of the real group ID or the saved set-group-ID. The precise details of what ID changes are permitted vary across implementations.</p>
<p>POSIX.1 makes no specification about the effect of these calls on the saved set-user-ID and saved set-group-ID.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, 4.3BSD (first appeared in 4.2BSD).</p>
<p>Setting the effective user (group) ID to the saved set-user-ID (saved set-group-ID) is possible since Linux 1.1.37 (1.1.38).</p>
<p>The original Linux <b>setreuid</b>() and <b>setregid</b>() system calls supported only 16-bit user and group IDs. Subsequently, Linux 2.4 added <b>setreuid32</b>() and <b>setregid32</b>(), supporting 32-bit IDs. The glibc <b>setreuid</b>() and <b>setregid</b>() wrapper functions transparently deal with the variations across kernel versions.</p> <h3>C library/kernel differences</h3>
<p>At the kernel level, user IDs and group IDs are a per-thread attribute. However, POSIX requires that all threads in a process share the same credentials. The NPTL threading implementation handles the POSIX requirements by providing wrapper functions for the various system calls that change process UIDs and GIDs. These wrapper functions (including those for <b>setreuid</b>() and <b>setregid</b>()) employ a signal-based technique to ensure that when one thread changes credentials, all of the other threads in the process also change their credentials. For details, see <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getgid/">getgid</a></b>(2), <b><a href="/docs/linux/man/2-getuid/">getuid</a></b>(2), <b><a href="/docs/linux/man/2-seteuid/">seteuid</a></b>(2), <b><a href="/docs/linux/man/2-setgid/">setgid</a></b>(2), <b><a href="/docs/linux/man/2-setresuid/">setresuid</a></b>(2), <b><a href="/docs/linux/man/2-setuid/">setuid</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)</p>
