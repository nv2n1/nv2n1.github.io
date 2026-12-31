---

title: "find_key_by_type_and_name(3)"
name: "find_key_by_type_and_name"
section: "3"
letter: "f"
url: "/docs/linux/man/3-find_key_by_type_and_name/"
description: "find_key_by_type_and_name – find a key by type and name"
---

<p>find_key_by_type_and_name – find a key by type and name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
key_serial_t find_key_by_type_and_name(const char *type,
    const char *description, key_serial_t destringid);</code></pre><h2>DESCRIPTION</h2>
<p><b>find_key_by_type_and_name</b>() searches for a key with the given <i>type</i> and exact <i>description</i>, firstly in the thread, process and session keyrings to which a process is subscribed and secondly in <i>/proc/keys</i>.</p>
<p>If a key is found, and <i>destringid</i> is not 0 and specifies a keyring, then the found key will be linked into it.</p> <h2>RETURN VALUE</h2>
<p>The function returns the ID of the key if a key was found or -1 otherwise.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>No key was found or the keyring specified is invalid.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The key or keyring have expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The key or keyring have been revoked.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The key is not accessible or keyring exists, but is not <b>writable</b> by the calling process.</dd>
</dl> <h2>LINKING</h2>
<p>When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7)</p>
