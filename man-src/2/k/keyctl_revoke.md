---
title: "KEYCTL_REVOKE(2)"
name: "keyctl_revoke"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_revoke/"
description: "keyctl_revoke – revoke a key"
---

<p>KEYCTL_REVOKE – revoke a key</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_REVOKE, key_serial_t key);</code></pre><h2>DESCRIPTION</h2>
<p>Revoke the key with the ID provided in <i>key</i>. The key is scheduled for garbage collection; it will no longer be findable, and will be unavailable for further operations. Further attempts to use the key will fail with the error <b>EKEYREVOKED</b>.</p>
<p>The caller must have <i>write</i> or <i>setattr</i> permission on the key.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_revoke/">keyctl_revoke</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_revoke/">keyctl_revoke</a></b>(3)</p>
