---
title: "KEYCTL_GET_SECURITY(2)"
name: "keyctl_get_security"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_get_security/"
description: "KEYCTL_GET_SECURITY – manipulate the kernel's key management facility"
---

<p>KEYCTL_GET_SECURITY – manipulate the kernel's key management facility</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(size_t n;
             SYS_keyctl, KEYCTL_GET_SECURITY, key_serial_t key,
             char buf[_Nullable n], size_t n);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>KEYCTL_GET_SECURITY</b> (since Linux 2.6.26)</dt> 
<dd>Get the LSM (Linux Security Module) security label of the specified key.</dd>
</dl>
<p>The ID of the key whose security label is to be fetched is specified in <i>key</i>. The security label (terminated by a null byte) will be placed in the buffer pointed to by <i>buf</i> argument; the size of the buffer must be provided in <i>n</i>.</p>
<p>If <i>buf</i> is specified as NULL or the buffer size specified in <i>n</i> is too small, the full size of the security label string (including the terminating null byte) is returned as the function result, and nothing is copied to the buffer.</p>
<p>The caller must have <i>view</i> permission on the specified key.</p>
<p>The returned security label string will be rendered in a form appropriate to the LSM in force. For example, with SELinux, it may look like:</p>

<pre>unconfined_u:unconfined_r:unconfined_t:s0-s0:c0.c1023
</pre><p>If no LSM is currently in force, then an empty string is placed in the buffer.</p> <h2>RETURN VALUE</h2>
<p>On success, the size of the LSM security label string (including the terminating null byte), irrespective of the provided buffer size.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_get_security/">keyctl_get_security</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.26.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_get_security/">keyctl_get_security</a></b>(3), <b>keyctl_get_security_alloc</b>(3)</p>
