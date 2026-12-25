---
title: "KEYCTL_LINK(2)"
name: "keyctl_link"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_link/"
description: "keyctl_link – link a key to a keyring"
---

<p>KEYCTL_LINK – link a key to a keyring</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_LINK, key_serial_t key,
             key_serial_t keyring);</code></pre><h2>DESCRIPTION</h2>
<p>Create a link from a keyring to a key.</p>
<p>The key to be linked is specified in <i>key</i>; the keyring is specified in <i>keyring</i>.</p>
<p>If a key with the same type and description is already linked in the keyring, then that key is displaced from the keyring.</p>
<p>Before creating the link, the kernel checks the nesting of the keyrings and returns appropriate errors if the link would produce a cycle or if the nesting of keyrings would be too deep (The limit on the nesting of keyrings is determined by the kernel constant <b>KEYRING_SEARCH_MAX_DEPTH</b>, defined with the value 6, and is necessary to prevent overflows on the kernel stack when recursively searching keyrings).</p>
<p>The caller must have <i>link</i> permission on the key being added and <i>write</i> permission on the keyring.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EDEADLK</b></dt> 
<dd>The requested link would result in a cycle.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>The requested link would cause the maximum nesting depth for keyrings to be exceeded.</dd> 
<dt><b>ENFILE</b> (before Linux 3.13)</dt> 
<dd>The keyring is full. (Before Linux 3.13, the available space for storing keyring links was limited to a single page of memory; since Linux 3.13, there is no fixed limit.)</dd>
</dl> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_link/">keyctl_link</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_link/">keyctl_link</a></b>(3), <b><a href="/docs/linux/man/2-keyctl_unlink/">KEYCTL_UNLINK</a></b>(2const)</p>
