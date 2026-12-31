---

title: "keyctl_session_to_parent(3)"
name: "keyctl_session_to_parent"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_session_to_parent/"
description: "keyctl_session_to_parent – set the parent process's session keyring"
---

<p>keyctl_session_to_parent – set the parent process's session keyring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_session_to_parent();</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_session_to_parent</b>() changes the session keyring to which the calling process's parent subscribes to be the that of the calling process.</p>
<p>The keyring must have <b>link</b> permission available to the calling process, the parent process must have the same UIDs/GIDs as the calling process, and the LSM must not reject the replacement. Furthermore, this may not be used to affect init or a kernel thread.</p>
<p>Note that the replacement will not take immediate effect upon the parent process, but will rather be deferred to the next time it returns to userspace from kernel space.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_session_to_parent</b>() returns 0. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to create a key.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The credentials of the parent don't match those of the caller.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The named keyring exists, but is not <b>linkable</b> by the calling process.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7), <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7)</p>
