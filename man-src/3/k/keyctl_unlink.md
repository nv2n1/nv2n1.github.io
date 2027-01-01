---
title: "keyctl_unlink(3)"
name: "keyctl_unlink"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_unlink/"
description: "keyctl_link, keyctl_unlink – link/unlink a key to/from a keyring"
---

<p>keyctl_link, keyctl_unlink – link/unlink a key to/from a keyring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_link(key_serial_t key, key_serial_t keyring);
long keyctl_unlink(key_serial_t key, key_serial_t keyring);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_link</b>() creates a link from <i>keyring</i> to <i>key</i>, displacing any link to another key of the same type and description in that keyring if one exists.</p>
<p><b>keyctl_unlink</b>() removes the link from <i>keyring</i> to <i>key</i> if it exists.</p>
<p>The caller must have <b>write</b> permission on a keyring to be able to create or remove links in it.</p>
<p>The caller must have <b>link</b> permission on a key to be able to create a link to it.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_link</b>() and <b>keyctl_unlink</b>() return <b>0</b>. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The key or the keyring specified are invalid.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The key or the keyring specified have expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The key or the keyring specified have been revoked.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The keyring exists, but is not <b>writable</b> by the calling process.</dd>
</dl>
<p>For <b>keyctl_link</b>() only:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to expand the keyring</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>Expanding the keyring would exceed the keyring owner's quota.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The key exists, but is not <b>linkable</b> by the calling process.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
