---
title: "KEYCTL_JOIN_SESSION_KEYRING(2)"
name: "keyctl_join_session_keyring"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_join_session_keyring/"
description: "KEYCTL_JOIN_SESSION_KEYRING – replace the session keyring this process subscribes to with a new one"
---

<p>KEYCTL_JOIN_SESSION_KEYRING – replace the session keyring this process subscribes to with a new one</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_JOIN_SESSION_KEYRING,
             char *_Nullable desc);</code></pre><h2>DESCRIPTION</h2>
<p>Replace the session keyring this process subscribes to with a new session keyring.</p>
<p>If <i>desc</i> is NULL, an anonymous keyring with the description &quot;_ses&quot; is created and the process is subscribed to that keyring as its session keyring, displacing the previous session keyring.</p>
<p>Otherwise, <i>desc</i> is treated as the description (name) of a keyring, and the behavior is as follows:</p>
<dl> 
<dt>•</dt> 
<dd>If a keyring with a matching description exists, the process will attempt to subscribe to that keyring as its session keyring if possible; if that is not possible, an error is returned. In order to subscribe to the keyring, the caller must have <i>search</i> permission on the keyring.</dd> 
<dt>•</dt> 
<dd>If a keyring with a matching description does not exist, then a new keyring with the specified description is created, and the process is subscribed to that keyring as its session keyring.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, the ID of the joined session keyring.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_join_session_keyring/">keyctl_join_session_keyring</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_join_session_keyring/">keyctl_join_session_keyring</a></b>(3)</p>
