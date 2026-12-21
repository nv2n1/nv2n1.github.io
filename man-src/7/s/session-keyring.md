---
title: "session-keyring(7)"
name: "session-keyring"
section: "7"
letter: "s"
url: "/docs/linux/man/7-session-keyring/"
description: "session-keyring – session shared process keyring"
---

<p>session-keyring – session shared process keyring</p> <h2>DESCRIPTION</h2>
<p>The session keyring is a keyring used to anchor keys on behalf of a process. It is typically created by <b><a href="/docs/linux/man/8-pam_keyinit/">pam_keyinit</a></b>(8) when a user logs in and a link will be added that refers to the <b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7). Optionally, <b><a href="/docs/linux/man/7-pam/">PAM</a></b>(7) may revoke the session keyring on logout. (In typical configurations, PAM does do this revocation.) The session keyring has the name (description) <i>_ses</i>.</p>
<p>A special serial number value, <b>KEY_SPEC_SESSION_KEYRING</b>, is defined that can be used in lieu of the actual serial number of the calling process's session keyring.</p>
<p>From the <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1) utility, '<b>@s</b>' can be used instead of a numeric key ID in much the same way.</p>
<p>A process's session keyring is inherited across <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), and <b><a href="/docs/linux/man/2-vfork/">vfork</a></b>(2). The session keyring is preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), even when the executable is set-user-ID or set-group-ID or has capabilities. The session keyring is destroyed when the last process that refers to it exits.</p>
<p>If a process doesn't have a session keyring when it is accessed, then, under certain circumstances, the <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7) will be attached as the session keyring and under others a new session keyring will be created. (See <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7) for further details.)</p> <h3>Special operations</h3>
<p>The <i>keyutils</i> library provides the following special operations for manipulating session keyrings:</p>
<dl> 
<dt><b><a href="/docs/linux/man/3-keyctl_join_session_keyring/">keyctl_join_session_keyring</a></b>(3)</dt> 
<dd>This operation allows the caller to change the session keyring that it subscribes to. The caller can join an existing keyring with a specified name (description), create a new keyring with a given name, or ask the kernel to create a new &quot;anonymous&quot; session keyring with the name &quot;_ses&quot;. (This function is an interface to the <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2) <b>KEYCTL_JOIN_SESSION_KEYRING</b> operation.)</dd> 
<dt><b><a href="/docs/linux/man/3-keyctl_session_to_parent/">keyctl_session_to_parent</a></b>(3)</dt> 
<dd>This operation allows the caller to make the parent process's session keyring to the same as its own. For this to succeed, the parent process must have identical security attributes and must be single threaded. (This function is an interface to the <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2) <b>KEYCTL_SESSION_TO_PARENT</b> operation.)</dd>
</dl>
<p>These operations are also exposed through the <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1) utility as:</p>

<pre>keyctl session
keyctl session - [&lt;prog&gt; &lt;arg1&gt; &lt;arg2&gt; ...]
keyctl session &lt;name&gt; [&lt;prog&gt; &lt;arg1&gt; &lt;arg2&gt; ...]
</pre><p>and:</p>

<pre>keyctl new_session
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/3-keyctl_join_session_keyring/">keyctl_join_session_keyring</a></b>(3), <b><a href="/docs/linux/man/3-keyctl_session_to_parent/">keyctl_session_to_parent</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-pam/">PAM</a></b>(7), <b><a href="/docs/linux/man/7-persistent-keyring/">persistent-keyring</a></b>(7), <b><a href="/docs/linux/man/7-process-keyring/">process-keyring</a></b>(7), <b><a href="/docs/linux/man/7-thread-keyring/">thread-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7), <b><a href="/docs/linux/man/8-pam_keyinit/">pam_keyinit</a></b>(8)</p>
