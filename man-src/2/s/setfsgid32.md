---

title: "setfsgid32(2)"
name: "setfsgid32"
section: "2"
letter: "s"
url: "/docs/linux/man/2-setfsgid32/"
description: "setfsgid – set group identity used for filesystem checks"
---

<p>setfsgid – set group identity used for filesystem checks</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/fsuid.h&gt;
[[deprecated]] int setfsgid(gid_t fsgid);</code></pre><h2>DESCRIPTION</h2>
<p>On Linux, a process has both a filesystem group ID and an effective group ID. The (Linux-specific) filesystem group ID is used for permissions checking when accessing filesystem objects, while the effective group ID is used for some other kinds of permissions checks (see <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)).</p>
<p>Normally, the value of the process's filesystem group ID is the same as the value of its effective group ID. This is so, because whenever a process's effective group ID is changed, the kernel also changes the filesystem group ID to be the same as the new value of the effective group ID. A process can cause the value of its filesystem group ID to diverge from its effective group ID by using <b>setfsgid</b>() to change its filesystem group ID to the value given in <i>fsgid</i>.</p>
<p><b>setfsgid</b>() will succeed only if the caller is the superuser or if <i>fsgid</i> matches either the caller's real group ID, effective group ID, saved set-group-ID, or current the filesystem user ID.</p> <h2>RETURN VALUE</h2>
<p>On both success and failure, this call returns the previous filesystem group ID of the caller.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 1.2.</p> <h3>C library/kernel differences</h3>
<p>In glibc 2.15 and earlier, when the wrapper for this system call determines that the argument can't be passed to the kernel without integer truncation (because the kernel is old and does not support 32-bit group IDs), it will return -1 and set <i>errno</i> to <b>EINVAL</b> without attempting the system call.</p> <h2>NOTES</h2>
<p>The filesystem group ID concept and the <b>setfsgid</b>() system call were invented for historical reasons that are no longer applicable on modern Linux kernels. See <b><a href="/docs/linux/man/2-setfsuid/">setfsuid</a></b>(2) for a discussion of why the use of both <b><a href="/docs/linux/man/2-setfsuid/">setfsuid</a></b>(2) and <b>setfsgid</b>() is nowadays unneeded.</p>
<p>The original Linux <b>setfsgid</b>() system call supported only 16-bit group IDs. Subsequently, Linux 2.4 added <b>setfsgid32</b>() supporting 32-bit IDs. The glibc <b>setfsgid</b>() wrapper function transparently deals with the variation across kernel versions.</p> <h2>BUGS</h2>
<p>No error indications of any kind are returned to the caller, and the fact that both successful and unsuccessful calls return the same value makes it impossible to directly determine whether the call succeeded or failed. Instead, the caller must resort to looking at the return value from a further call such as <i>setfsgid(-1)</i> (which will always fail), in order to determine if a preceding call to <b>setfsgid</b>() changed the filesystem group ID. At the very least, <b>EPERM</b> should be returned when the call fails (because the caller lacks the <b>CAP_SETGID</b> capability).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-setfsuid/">setfsuid</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)</p>
