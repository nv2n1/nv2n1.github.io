---

title: "keyctl_clear(3)"
name: "keyctl_clear"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_clear/"
description: "keyctl_clear – clear a keyring"
---

<p>keyctl_clear – clear a keyring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_clear(key_serial_t keyring);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_clear</b>() clears the contents of a <i>keyring</i>.</p>
<p>The caller must have <b>write</b> permission on a keyring to be able to clear it.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_clear</b>() returns <b>0</b>. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The keyring specified is invalid.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The keyring specified has expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The keyring specified had been revoked.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The keyring exists, but is not <b>writable</b> by the calling process.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
