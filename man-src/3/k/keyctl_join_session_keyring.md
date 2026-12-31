---

title: "keyctl_join_session_keyring(3)"
name: "keyctl_join_session_keyring"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_join_session_keyring/"
description: "keyctl_join_session_keyring – join a different session keyring"
---

<p>keyctl_join_session_keyring – join a different session keyring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
key_serial_t keyctl_join_session_keyring(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_join_session_keyring</b>() changes the session keyring to which a process is subscribed.</p>
<p>If <i>name</i> is <b>NULL</b> then a new anonymous keyring will be created, and the process will be subscribed to that.</p>
<p>If <i>name</i> points to a string, then if a keyring of that name is available, the process will attempt to subscribe to that keyring, giving an error if that is not permitted; otherwise a new keyring of that name is created and attached as the session keyring.</p>
<p>To attach to an extant named keyring, the keyring must have <b>search</b> permission available to the calling process.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_join_session_keyring</b>() returns the serial number of the key it found or created. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to create a key.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The key quota for this user would be exceeded by creating this key or linking it to the keyring.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The named keyring exists, but is not <b>searchable</b> by the calling process.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7), <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7)</p>
