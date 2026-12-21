---
title: "KEYCTL_DESCRIBE(2)"
name: "keyctl_describe"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_describe/"
description: "KEYCTL_DESCRIBE – describe a key"
---

<p>KEYCTL_DESCRIBE – describe a key</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(size_t size;
             SYS_keyctl, KEYCTL_DESCRIBE, key_serial_t key,
             char desc[_Nullable size], size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>Obtain a string describing the attributes of a specified key.</p>
<p>The ID of the key to be described is specified in <i>key</i>. The descriptive string is returned in the buffer pointed to by <i>desc</i>; <i>size</i> specifies the size of that buffer in bytes.</p>
<p>The key must grant the caller <i>view</i> permission.</p>
<p>The returned string is null-terminated and contains the following information about the key:</p>
<p> <br/> <i>type</i>;<i>uid</i>;<i>gid</i>;<i>perm</i>;<i>description</i> <br/>
</p>
<p>In the above, <i>type</i> and <i>description</i> are strings, <i>uid</i> and <i>gid</i> are decimal strings, and <i>perm</i> is a hexadecimal permissions mask. The descriptive string is written with the following format:</p>

<pre>%s;%d;%d;%08x;%s
</pre><p><b>Note: the intention is that the descriptive string should</b> <b>be extensible in future kernel versions.</b> In particular, the <i>description</i> field will not contain semicolons; it should be parsed by working backwards from the end of the string to find the last semicolon. This allows future semicolon-delimited fields to be inserted in the descriptive string in the future.</p>
<p>Writing to the buffer is attempted only when <i>desc</i> is non-NULL and the specified buffer size is large enough to accept the descriptive string (including the terminating null byte). In order to determine whether the buffer size was too small, check to see if the return value of the operation is greater than <i>size</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, the size of the description (including the terminating null byte), irrespective of the provided buffer size.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_describe/">keyctl_describe</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_describe/">keyctl_describe</a></b>(3), <b>keyctl_describe_alloc</b>(3)</p>
