---
title: "KEYCTL_CHOWN(2)"
name: "keyctl_chown"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_chown/"
description: "keyctl_chown – change the ownership of a key"
---

<p>KEYCTL_CHOWN – change the ownership of a key</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_CHOWN, key_serial_t key,
             uid_t uid, gid_t gid);</code></pre><h2>DESCRIPTION</h2>
<p>Change the ownership (user and group ID) of a key.</p>
<p><i>key</i> contains the key ID. <i>uid</i> contains the new user ID (or -1 in case the user ID shouldn't be changed). <i>gid</i> contains the new group ID (or -1 in case the group ID shouldn't be changed).</p>
<p>The key must grant the caller <i>setattr</i> permission.</p>
<p>For the UID to be changed, or for the GID to be changed to a group the caller is not a member of, the caller must have the <b>CAP_SYS_ADMIN</b> capability (see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)).</p>
<p>If the UID is to be changed, the new user must have sufficient quota to accept the key. The quota deduction will be removed from the old user to the new user should the UID be changed.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_chown/">keyctl_chown</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_chown/">keyctl_chown</a></b>(3)</p>
