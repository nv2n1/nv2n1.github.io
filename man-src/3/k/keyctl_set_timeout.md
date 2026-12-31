---

title: "keyctl_set_timeout(3)"
name: "keyctl_set_timeout"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_set_timeout/"
description: "keyctl_set_timeout – set the expiration timer on a key"
---

<p>keyctl_set_timeout – set the expiration timer on a key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_set_timeout(key_serial_t key, unsigned timeout);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_set_timeout</b>() sets the expiration timer on a key to <i>timeout</i> seconds into the future. Setting <i>timeout</i> to <b>zero</b> cancels the expiration, assuming the key hasn't already expired.</p>
<p>When the key expires, further attempts to access it will be met with error <b>EKEYEXPIRED</b>.</p>
<p>The caller must have <b>setattr</b> permission on a key to be able to change its permissions mask.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_set_timeout</b>() returns <b>0 .</b> On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The specified key does not exist.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The specified key has already expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The specified key has been revoked.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The named key exists, but does not grant <b>setattr</b> permission to the calling process.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
