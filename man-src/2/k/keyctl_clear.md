---
title: "KEYCTL_CLEAR(2)"
name: "keyctl_clear"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_clear/"
description: "keyctl_clear – clear a keyring"
---

<p>KEYCTL_CLEAR – clear a keyring</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_CLEAR, key_serial_t key);</code></pre><h2>DESCRIPTION</h2>
<p>Clear the contents of (i.e., unlink all keys from) a keyring.</p>
<p>The ID of the key (which must be of keyring type) is provided in <i>key</i>.</p>
<p>The caller must have <i>write</i> permission on the keyring.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_clear/">keyctl_clear</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_clear/">keyctl_clear</a></b>(3)</p>
