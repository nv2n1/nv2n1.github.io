---
title: "KEYCTL_SESSION_TO_PARENT(2)"
name: "keyctl_session_to_parent"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_session_to_parent/"
description: "keyctl_session_to_parent – set the parent process's session keyring"
---

<p>KEYCTL_SESSION_TO_PARENT – set the parent process's session keyring</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_SESSION_TO_PARENT);</code></pre><h2>DESCRIPTION</h2>
<p>Replace the session keyring to which the <i>parent</i> of the calling process subscribes with the session keyring of the calling process.</p>
<p>The keyring will be replaced in the parent process at the point where the parent next transitions from kernel space to user space.</p>
<p>The keyring must exist and must grant the caller <i>link</i> permission. The parent process must be single-threaded and have the same effective ownership as this process and must not be set-user-ID or set-group-ID. The UID of the parent process's existing session keyring (f it has one), as well as the UID of the caller's session keyring much match the caller's effective UID.</p>
<p>The fact that it is the parent process that is affected by this operation allows a program such as the shell to start a child process that uses this operation to change the shell's session keyring. (This is what the <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1) <b>new_session</b> command does.)</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>All of the UIDs (GIDs) of the parent process do not match the effective UID (GID) of the calling process.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The UID of the parent's existing session keyring or the UID of the caller's session keyring did not match the effective UID of the caller.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The parent process is not single-threaded.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The parent process is <b><a href="/docs/linux/man/1-init/">init</a></b>(1) or a kernel thread.</dd>
</dl> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_session_to_parent/">keyctl_session_to_parent</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.32.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_session_to_parent/">keyctl_session_to_parent</a></b>(3)</p>
