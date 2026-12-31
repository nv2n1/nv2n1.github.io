---

title: "keyctl_revoke(3)"
name: "keyctl_revoke"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_revoke/"
description: "keyctl_revoke – revoke a key"
---

<p>keyctl_revoke – revoke a key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_revoke(key_serial_t key);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_revoke</b>() marks a key as being revoked.</p>
<p>After this operation has been performed on a key, attempts to access it will meet with error <b>EKEYREVOKED</b>.</p>
<p>The caller must have <b>write</b> permission on a key to be able to revoke it.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_revoke</b>() returns <b>0</b>. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The specified key does not exist.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The key has already been revoked.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The named key exists, but is not <b>writable</b> by the calling process.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
