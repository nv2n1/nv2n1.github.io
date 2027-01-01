---
title: "keyctl_assume_authority(3)"
name: "keyctl_assume_authority"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_assume_authority/"
description: "keyctl_assume_authority, keyctl_instantiate, keyctl_instantiate_iov, keyctl_reject, keyctl_negate – key instantiation functions"
---

<p>keyctl_assume_authority, keyctl_instantiate, keyctl_instantiate_iov, keyctl_reject, keyctl_negate – key instantiation functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_assume_authority(key_serial_t key);
long keyctl_instantiate(key_serial_t key, const void *payload,
size_t plen, key_serial_t keyring);
long keyctl_instantiate_iov(key_serial_t key,
const struct iovec *payload_iov, unsigned ioc,
key_serial_t keyring);
long keyctl_negate(key_serial_t key, unsigned timeout,
key_serial_t keyring);
long keyctl_reject(key_serial_t key, unsigned timeout,
unsigned error, key_serial_t keyring);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_assume_authority</b>() assumes the authority for the calling thread to deal with and instantiate the specified uninstantiated <i>key</i>.</p>
<p>The calling thread must have the appropriate authorisation key resident in one of its keyrings for this to succeed, and that authority must not have been revoked.</p>
<p>The authorising key is allocated by <b>request_key()</b> when it needs to invoke userspace to generate a key for the requesting process. This is then attached to one of the keyrings of the userspace process to which the task of instantiating the key is given:</p>
<dl> 
 
<dd>requester -&gt; request_key() -&gt; instantiator</dd>
</dl>
<p>Calling this function modifies the way <b>request_key</b>() works when called thereafter by the calling (instantiator) thread; once the authority is assumed, the keyrings of the initial process are added to the search path, using the initial process's UID, GID, groups and security context.</p>
<p>If a thread has multiple instantiations to deal with, it may call this function to change the authorisation key currently in effect. Supplying a <b>zero</b> <i>key</i> de-assumes the currently assumed authority.</p>
<p><b>NOTE!</b> This is a per-thread setting and not a per-process setting so that a multithreaded process can be used to instantiate several keys at once.</p>
<p><b>keyctl_instantiate</b>() instantiates the payload of an uninstantiated key from the data specified. <i>payload</i> and <i>plen</i> specify the data for the new payload. <i>payload</i> may be NULL and <i>plen</i> may be zero if the key type permits that. The key type may reject the data if it's in the wrong format or in some other way invalid.</p>
<p><b>keyctl_instantiate_iov</b>() is similar, but the data is passed in an array of iovec structs instead of in a flat buffer. <i>payload_iov</i> points to the base of the array and <i>ioc</i> indicates how many elements there are. <i>payload_iov</i> may be NULL or <i>ioc</i> may be zero to indicate that no data is being supplied.</p>
<p><b>keyctl_reject</b>() marks a key as negatively instantiated and sets the expiration timer on it. <i>timeout</i> specifies the lifetime of the key in seconds. <i>error</i> specifies the error to be returned when a search hits the key (this is typically <b>EKEYREJECTED</b>, <b>EKEYREVOKED</b> or <b>EKEYEXPIRED</b>). Note that <b>keyctl_reject</b>() falls back to <b>keyctl_negate</b>() if the kernel does not support it.</p>
<p><b>keyctl_negate</b>() as <b>keyctl_reject</b>() with an error code of <i>ENOKEY</i><b>.</b></p>
<p>Only a key for which authority has been assumed may be instantiated or negatively instantiated, and once instantiated, the authorisation key will be revoked and the requesting process will be able to resume.</p>
<p>The destination <i>keyring</i>, if given, is assumed to belong to the initial requester, and not the instantiating process. Therefore, the special keyring IDs refer to the requesting process's keyrings, not the caller's, and the requester's UID, etc. will be used to access them.</p>
<p>The destination keyring can be <b>zero</b> if no extra link is desired.</p>
<p>The requester, not the caller, must have <b>write</b> permission on the destination for a link to be made there.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_instantiate</b>() returns <b>0</b>. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The key or keyring specified is invalid.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The keyring specified has expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The key or keyring specified had been revoked, or the authorisation has been revoked.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The payload data was invalid.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to store the new payload or to expand the destination keyring.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The key quota for the key's user would be exceeded by increasing the size of the key to accommodate the new payload or the key quota for the keyring's user would be exceeded by expanding the destination keyring.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The key exists, but is not <b>writable</b> by the requester.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7), <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8)</p>
