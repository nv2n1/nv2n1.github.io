---
title: "KEYCTL_GET_PERSISTENT(2)"
name: "keyctl_get_persistent"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_get_persistent/"
description: "keyctl_get_persistent – get the persistent keyring for a user"
---

<p>KEYCTL_GET_PERSISTENT – get the persistent keyring for a user</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_GET_PERSISTENT, uid_t uid,
             key_serial_t keyring);</code></pre><h2>DESCRIPTION</h2>
<p>Get the persistent keyring (<b><a href="/docs/linux/man/7-persistent-keyring/">persistent-keyring</a></b>(7)) for a specified user and link it to a specified keyring.</p>
<p>The user ID is specified in <i>uid</i>. If the value -1 is specified, the caller's real user ID is used. The ID of the destination keyring is specified in <i>keyring</i>.</p>
<p>The caller must have the <b>CAP_SETUID</b> capability in its user namespace in order to fetch the persistent keyring for a user ID that does not match either the real or effective user ID of the caller.</p>
<p>If the call is successful, a link to the persistent keyring is added to the keyring whose ID was specified in <i>keyring</i>.</p>
<p>The caller must have <i>write</i> permission on the keyring.</p>
<p>The persistent keyring will be created by the kernel if it does not yet exist.</p>
<p>Each time the <b>KEYCTL_GET_PERSISTENT</b> operation is performed, the persistent keyring will have its expiration timeout reset to the value in:</p>

<pre>/proc/sys/kernel/keys/persistent_keyring_expiry
</pre><p>Should the timeout be reached, the persistent keyring will be removed and everything it pins can then be garbage collected.</p>
<p>Persistent keyrings were added in Linux 3.13.</p> <h2>RETURN VALUE</h2>
<p>On success, the ID of the persistent keyring.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd><i>uid</i> specified a UID other than the calling thread's real or effective UID, and the caller did not have the <b>CAP_SETUID</b> capability.</dd>
</dl> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_get_persistent/">keyctl_get_persistent</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.13.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_get_persistent/">keyctl_get_persistent</a></b>(3)</p>
