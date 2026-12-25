---
title: "KEYCTL_READ(2)"
name: "keyctl_read"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_read/"
description: "keyctl_read – read a key"
---

<p>KEYCTL_READ – read a key</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(size_t size;
             SYS_keyctl, KEYCTL_READ, key_serial_t key,
             char buf[_Nullable size], size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>Read the payload data of a key.</p>
<p>The ID of the key whose payload is to be read is specified in <i>key</i>. This can be the ID of an existing key, or any of the special key IDs listed for <b><a href="/docs/linux/man/2-keyctl_get_keyring_id/">KEYCTL_GET_KEYRING_ID</a></b>(2const).</p>
<p>The payload is placed in the buffer pointed by <i>buf</i>; the size of that buffer must be specified in <i>size</i>.</p>
<p>The returned data will be processed for presentation according to the key type. For example, a keyring will return an array of <i>key_serial_t</i> entries representing the IDs of all the keys that are linked to it. The <i>user</i> key type will return its data as is.</p>
<p>If <i>buf</i> is not NULL, as much of the payload data as will fit is copied into the buffer. On a successful return, the return value is always the total size of the payload data. To determine whether the buffer was of sufficient size, check to see that the return value is less than or equal to the value supplied in <i>size</i>.</p>
<p>The key must either grant the caller <i>read</i> permission, or grant the caller <i>search</i> permission when searched for from the process keyrings (i.e., the key is possessed).</p> <h2>RETURN VALUE</h2>
<p>On success, the amount of data that is available in the key, irrespective of the provided buffer size.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The key type does not support reading (e.g., the type is <i>&quot;login&quot;</i>).</dd>
</dl> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_read/">keyctl_read</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_read/">keyctl_read</a></b>(3), <b>keyctl_read_alloc</b>(3)</p>
