---
title: "keyctl_move(3)"
name: "keyctl_move"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_move/"
description: "keyctl_move – Move a key between keyrings"
---

<p>keyctl_move – Move a key between keyrings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_move(key_serial_t key, key_serial_t from_keyring,
                 key_serial_t to_keyring, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_move</b>() atomically unlinks <i>key</i> from <i>from_keyring</i> and links it into <i>to_keyring</i> in a single operation. Depending on the flags set, a link to any matching key in to_keyring may get displaced.</p>
<p><i>flags</i> is a bitwise-OR of zero or more of the following flags:</p>
<dl> 
<dt><b>KEYCTL_MOVE_EXCL</b></dt> 
<dd>If there's a matching key in to_keyring, don't displace it but rather return an error.</dd>
</dl>
<p>The caller must have <b>write</b> permission on both keyring to be able to create or remove links in them.</p>
<p>The caller must have <b>link</b> permission on a key to be able to create a new link to it.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_move</b>() return <b>0</b>. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The key or one of the keyrings specified are invalid.</dd> 
<dt><b>ENOKEY</b></dt> 
<dd>A key with the same type and description is present in to_keyring and KEYCTL_MOVE_EXCL is set.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The key or one of the keyrings specified have expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The key or one of the keyrings specified have been revoked.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The key exists, but is not <b>linkable</b> by the calling process.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The keyrings exist, but are not <b>writable</b> by the calling process.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to effect the changes.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>Expanding to_keyring would exceed the keyring owner's quota.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
