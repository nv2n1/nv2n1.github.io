---
title: "KEYCTL_ASSUME_AUTHORITY(2)"
name: "keyctl_assume_authority"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_assume_authority/"
description: "keyctl_assume_authority – assume the authority to instantiate a key"
---

<p>KEYCTL_ASSUME_AUTHORITY – assume the authority to instantiate a key</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_ASSUME_AUTHORITY, key_serial_t key);</code></pre><h2>DESCRIPTION</h2>
<p>Assume (or divest) the authority for the calling thread to instantiate a key.</p>
<p>The <i>key</i> argument specifies either a nonzero key ID to assume authority, or the value 0 to divest authority.</p>
<p>If <i>key</i> is nonzero, then it specifies the ID of an uninstantiated key for which authority is to be assumed. That key can then be instantiated using one of <b><a href="/docs/linux/man/2-keyctl_instantiate/">KEYCTL_INSTANTIATE</a></b>(2const), <b><a href="/docs/linux/man/2-keyctl_instantiate_iov/">KEYCTL_INSTANTIATE_IOV</a></b>(2const), <b><a href="/docs/linux/man/2-keyctl_reject/">KEYCTL_REJECT</a></b>(2const), or <b><a href="/docs/linux/man/2-keyctl_negate/">KEYCTL_NEGATE</a></b>(2const). Once the key has been instantiated, the thread is automatically divested of authority to instantiate the key.</p>
<p>Authority over a key can be assumed only if the calling thread has present in its keyrings the authorization key that is associated with the specified key. (In other words, the <b>KEYCTL_ASSUME_AUTHORITY</b> operation is available only from a <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8)-style program; see <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2) for an explanation of how this operation is used.) The caller must have <i>search</i> permission on the authorization key.</p>
<p>If the specified key has a matching authorization key, then the ID of that key is returned. The authorization key can be read (<b><a href="/docs/linux/man/2-keyctl_read/">KEYCTL_READ</a></b>(2const)) to obtain the callout information passed to <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2).</p>
<p>If the ID given in <i>key</i> is 0, then the currently assumed authority is cleared (divested), and the value 0 is returned.</p>
<p>The <b>KEYCTL_ASSUME_AUTHORITY</b> mechanism allows a program such as <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8) to assume the necessary authority to instantiate a new uninstantiated key that was created as a consequence of a call to <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2). For further information, see <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2) and the kernel source file <i>Documentation/security/keys/request-key.rst</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, either 0, if the ID given was 0, or the ID of the authorization key matching the specified key, if a nonzero key ID was provided.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b>keyctl_assume_authority</b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.16.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b>keyctl_assume_authority</b>(3)</p>
