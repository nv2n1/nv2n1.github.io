---
title: "KEYCTL_INSTANTIATE_IOV(2)"
name: "keyctl_instantiate_iov"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_instantiate_iov/"
description: "KEYCTL_INSTANTIATE, KEYCTL_INSTANTIATE_IOV, KEYCTL_NEGATE, KEYCTL_REJECT – key instantiation functions"
---

<p>KEYCTL_INSTANTIATE, KEYCTL_INSTANTIATE_IOV, KEYCTL_NEGATE, KEYCTL_REJECT – key instantiation functions</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(size_t n;
             SYS_keyctl, KEYCTL_INSTANTIATE, key_serial_t key,
             const void payload[n], size_t n,
             key_serial_t keyring);
long syscall(size_t n;
             SYS_keyctl, KEYCTL_INSTANTIATE_IOV, key_serial_t key,
             const struct iovec payload[n], unsigned int n,
             key_serial_t keyring);
long syscall(SYS_keyctl, KEYCTL_NEGATE, key_serial_t key,
             unsigned int timeout, key_serial_t keyring);
long syscall(SYS_keyctl, KEYCTL_REJECT, key_serial_t key,
             unsigned int timeout, int error, key_serial_t keyring);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>KEYCTL_INSTANTIATE</b></dt> 
<dd>(Positively) instantiate an uninstantiated key with a specified payload.</dd>
<dd>The ID of the key to be instantiated is provided in <i>key</i>.</dd> 
 
<dd>The key payload is specified in the buffer pointed to by <i>payload</i>; the size of that buffer is specified in <i>n</i>.</dd> 
 
<dd>The payload may be a null pointer and the buffer size may be 0 if this is supported by the key type (e.g., it is a keyring).</dd> 
 
<dd>The operation may be fail if the payload data is in the wrong format or is otherwise invalid.</dd> 
 
<dd>If <i>keyring</i> is nonzero, then, subject to the same constraints and rules as <b><a href="/docs/linux/man/2-keyctl_link/">KEYCTL_LINK</a></b>(2const), the instantiated key is linked into the keyring whose ID specified in <i>keyring</i>.</dd> 
 
<dd>The caller must have the appropriate authorization key, and once the uninstantiated key has been instantiated, the authorization key is revoked. In other words, this operation is available only from a <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8)-style program. See <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2) for an explanation of uninstantiated keys and key instantiation.</dd></dl>
<dl> 
<dt><b>KEYCTL_INSTANTIATE_IOV</b></dt> 
<dd>Instantiate an uninstantiated key with a payload specified via a vector of buffers.</dd>
<dd>This operation is the same as <b>KEYCTL_INSTANTIATE</b>, but the payload data is specified as an array of <i>iovec</i> structures (see <b><a href="/docs/linux/man/3-iovec/">iovec</a></b>(3type)).</dd> 
 
<dd>The pointer to the payload vector is specified in <i>payload</i>. The number of items in the vector is specified in <i>n</i>.</dd> 
 
<dd>The <i>key</i> and <i>keyring</i> are interpreted as for <b>KEYCTL_INSTANTIATE</b>.</dd></dl>
<dl> 
<dt><b>KEYCTL_NEGATE</b></dt> 
<dd>Negatively instantiate an uninstantiated key.</dd>
<dd>This operation is equivalent to the call:</dd> 
 
<dd><pre>keyctl(KEYCTL_REJECT, key, timeout, ENOKEY, keyring);
    </pre> </dd></dl>
<dl> 
<dt><b>KEYCTL_REJECT</b></dt> 
<dd>Mark a key as negatively instantiated and set an expiration timer on the key. This operation provides a superset of the functionality of the earlier <b>KEYCTL_NEGATE</b> operation.</dd>
<dd>The ID of the key that is to be negatively instantiated is specified in <i>key</i>. The <i>timeout</i> argument specifies the lifetime of the key, in seconds. The <i>error</i> argument specifies the error to be returned when a search hits this key; typically, this is one of <b>EKEYREJECTED</b>, <b>EKEYREVOKED</b>, or <b>EKEYEXPIRED</b>.</dd> 
 
<dd>If <i>keyring</i> is nonzero, then, subject to the same constraints and rules as <b><a href="/docs/linux/man/2-keyctl_link/">KEYCTL_LINK</a></b>(2const), the negatively instantiated key is linked into the keyring whose ID is specified in <i>keyring</i>.</dd> 
 
<dd>The caller must have the appropriate authorization key. In other words, this operation is available only from a <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8)-style program. See <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2).</dd> 
 
<dd>The caller must have the appropriate authorization key, and once the uninstantiated key has been instantiated, the authorization key is revoked. In other words, this operation is available only from a <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8)-style program. See <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2) for an explanation of uninstantiated keys and key instantiation.</dd></dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>VERSIONS</h2>
<p>Wrappers are provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_instantiate/">keyctl_instantiate</a></b>(3), <b>keyctl_instantiate_iov</b>(3), <b>keyctl_negate</b>(3), and <b>keyctl_reject</b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>KEYCTL_INSTANTIATE</b></dt> 
 
<dt><b>KEYCTL_NEGATE</b></dt> 
<dd>Linux 2.6.10.</dd> 
<dt><b>KEYCTL_INSTANTIATE_IOV</b></dt> 
 
<dt><b>KEYCTL_REJECT</b></dt> 
<dd>Linux 2.6.39.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_instantiate/">keyctl_instantiate</a></b>(3), <b>keyctl_instantiate_iov</b>(3), <b>keyctl_negate</b>(3), <b>keyctl_reject</b>(3)</p>
