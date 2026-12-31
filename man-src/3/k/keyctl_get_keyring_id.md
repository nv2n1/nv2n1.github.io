---
title: "keyctl_get_keyring_id(3)"
name: "keyctl_get_keyring_id"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_get_keyring_id/"
description: "keyctl_get_keyring_ID – get the ID of a special keyring"
---

<p>keyctl_get_keyring_ID – get the ID of a special keyring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
key_serial_t keyctl_get_keyring_ID(key_serial_t key,
 int create);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_get_keyring_ID</b>() maps a special <i>key</i> or keyring ID to the serial number of the key actually representing that feature. The serial number will be returned if that key exists.</p>
<p>If the key or keyring does not yet exist, then if <i>create</i> is non-zero, the key or keyring will be created if it is appropriate to do so.</p>
<p>The following special key IDs may be specified as <i>key</i>:</p>
<dl> 
<dt><b>KEY_SPEC_THREAD_KEYRING</b></dt> 
<dd>This specifies the caller's thread-specific keyring.</dd> 
<dt><b>KEY_SPEC_PROCESS_KEYRING</b></dt> 
<dd>This specifies the caller's process-specific keyring.</dd> 
<dt><b>KEY_SPEC_SESSION_KEYRING</b></dt> 
<dd>This specifies the caller's session-specific keyring.</dd> 
<dt><b>KEY_SPEC_USER_KEYRING</b></dt> 
<dd>This specifies the caller's UID-specific keyring.</dd> 
<dt><b>KEY_SPEC_USER_SESSION_KEYRING</b></dt> 
<dd>This specifies the caller's UID-session keyring.</dd> 
<dt><b>KEY_SPEC_REQKEY_AUTH_KEY</b></dt> 
<dd>This specifies the authorisation key created by <b>request_key</b>() and passed to the process it spawns to generate a key.</dd>
</dl>
<p>If a valid keyring ID is passed in, then this will simply be returned if the key exists; an error will be issued if it doesn't exist.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_get_keyring_ID</b>() returns the serial number of the key it found. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>No matching key was found.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to create a key.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The key quota for this user would be exceeded by creating this key or linking it to the keyring.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
