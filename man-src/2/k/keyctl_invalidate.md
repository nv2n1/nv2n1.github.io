---
title: "KEYCTL_INVALIDATE(2)"
name: "keyctl_invalidate"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_invalidate/"
description: "keyctl_invalidate – invalidate a key"
---

<p>KEYCTL_INVALIDATE – invalidate a key</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_INVALIDATE, key_serial_t key);</code></pre><h2>DESCRIPTION</h2>
<p>Mark a key as invalid.</p>
<p>The ID of the key to be invalidated is specified in <i>key</i>.</p>
<p>To invalidate a key, the caller must have <i>search</i> permission on the key.</p>
<p>This operation marks the key as invalid and schedules immediate garbage collection. The garbage collector removes the invalidated key from all keyrings and deletes the key when its reference count reaches zero. After this operation, the key will be ignored by all searches, even if it is not yet deleted.</p>
<p>Keys that are marked invalid become invisible to normal key operations immediately, though they are still visible in <i>/proc/keys</i> (marked with an 'i' flag) until they are actually removed.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_invalidate/">keyctl_invalidate</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.5.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_invalidate/">keyctl_invalidate</a></b>(3)</p>
