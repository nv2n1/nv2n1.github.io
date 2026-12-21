---
title: "KEYCTL_SET_TIMEOUT(2)"
name: "keyctl_set_timeout"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_set_timeout/"
description: "KEYCTL_SET_TIMEOUT – set the expiration timer on a key"
---

<p>KEYCTL_SET_TIMEOUT – set the expiration timer on a key</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_SET_TIMEOUT, key_serial_t key, time_t t);</code></pre><h2>DESCRIPTION</h2>
<p>Set a timeout on a key.</p>
<p>The ID of the key is specified in <i>key</i>. The timeout value, in seconds from the current time, is specified in <i>t</i>. The timeout is measured against the realtime clock.</p>
<p>Specifying the timeout value as 0 clears any existing timeout on the key.</p>
<p>The <i>/proc/keys</i> file displays the remaining time until each key will expire. (This is the only method of discovering the timeout on a key.)</p>
<p>The caller must either have the <i>setattr</i> permission on the key or hold an instantiation authorization token for the key (see <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2)).</p>
<p>The key and any links to the key will be automatically garbage collected after the timeout expires. Subsequent attempts to access the key will then fail with the error <b>EKEYEXPIRED</b>.</p>
<p>This operation cannot be used to set timeouts on revoked, expired, or negatively instantiated keys.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_set_timeout/">keyctl_set_timeout</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.16.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_set_timeout/">keyctl_set_timeout</a></b>(3)</p>
