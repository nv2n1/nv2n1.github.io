---

title: "keyctl_update(3)"
name: "keyctl_update"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_update/"
description: "keyctl_update – update a key"
---

<p>keyctl_update – update a key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_update(key_serial_t key, const void *payload,
size_t plen);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_update</b>() updates the payload of a key if the key type permits it.</p>
<p>The caller must have <b>write</b> permission on a key to be able to update it.</p>
<p><i>payload</i> and <i>plen</i> specify the data for the new payload. <i>payload</i> may be NULL and <i>plen</i> may be zero if the key type permits that. The key type may reject the data if it's in the wrong format or in some other way invalid.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_update</b>() returns <b>0</b>. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The key specified is invalid.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The key specified has expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The key specified had been revoked.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The payload data was invalid.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to store the new payload.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The key quota for this user would be exceeded by increasing the size of the key to accommodate the new payload.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The key exists, but is not <b>writable</b> by the calling process.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The key type does not support the update operation on its keys.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
