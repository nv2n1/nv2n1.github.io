---
title: "KEYCTL_UNLINK(2)"
name: "keyctl_unlink"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_unlink/"
description: "keyctl_unlink – unlink a key from a keyring"
---

<p>KEYCTL_UNLINK – unlink a key from a keyring</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_UNLINK, key_serial_t key,
             key_serial_t keyring);</code></pre><h2>DESCRIPTION</h2>
<p>Unlink a key from a keyring.</p>
<p>The ID of the key to be unlinked is specified in <i>key</i>; the ID of the keyring from which it is to be unlinked is specified in <i>keyring</i>.</p>
<p>If the key is not currently linked into the keyring, an error results.</p>
<p>The caller must have <i>write</i> permission on the keyring from which the key is being removed.</p>
<p>If the last link to a key is removed, then that key will be scheduled for destruction.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd>The key to be unlinked isn't linked to the keyring.</dd>
</dl> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b>keyctl_unlink</b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b>keyctl_unlink</b>(3), <b><a href="/docs/linux/man/2-keyctl_link/">KEYCTL_LINK</a></b>(2const)</p>
