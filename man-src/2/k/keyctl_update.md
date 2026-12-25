---
title: "KEYCTL_UPDATE(2)"
name: "keyctl_update"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_update/"
description: "keyctl_update – update a key's data payload"
---

<p>KEYCTL_UPDATE – update a key's data payload</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(size_t size;
             SYS_keyctl, KEYCTL_UPDATE, key_serial_t key,
             void payload[size], size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>Update a key's data payload.</p>
<p><i>key</i> specifies the ID of the key to be updated. <i>payload</i> points to the new payload and <i>size</i> contains the new payload size in bytes.</p>
<p>The caller must have <i>write</i> permission on the key specified and the key type must support updating.</p>
<p>A negatively instantiated key (see <b><a href="/docs/linux/man/2-keyctl_reject/">KEYCTL_REJECT</a></b>(2const)) can be positively instantiated with this operation.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt>The key type does not support updating.</dt> 

</dl> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_update/">keyctl_update</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_update/">keyctl_update</a></b>(3)</p>
