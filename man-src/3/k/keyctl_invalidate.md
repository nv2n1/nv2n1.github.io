---

title: "keyctl_invalidate(3)"
name: "keyctl_invalidate"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_invalidate/"
description: "keyctl_invalidate – invalidate a key"
---

<p>keyctl_invalidate – invalidate a key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_invalidate(key_serial_t key);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_invalidate</b>() invalidates a <i>key</i>. The key is scheduled for immediate removal from all the keyrings that point to it, after which it will be deleted. The key will be ignored by all searches once this function is called even if it is not yet fully dealt with.</p>
<p>The caller must have <b>search</b> permission on a key to be able to invalidate it.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_invalidate</b>() returns <b>0</b>. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The key specified is invalid.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The key specified has expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The key specified had been revoked.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The key exists, but is not <b>searchable</b> by the calling process.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
