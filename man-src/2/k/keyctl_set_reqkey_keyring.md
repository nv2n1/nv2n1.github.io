---
title: "KEYCTL_SET_REQKEY_KEYRING(2)"
name: "keyctl_set_reqkey_keyring"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_set_reqkey_keyring/"
description: "keyctl_set_reqkey_keyring – set the implicit destination keyring"
---

<p>KEYCTL_SET_REQKEY_KEYRING – set the implicit destination keyring</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_SET_REQKEY_KEYRING, int op);</code></pre><h2>DESCRIPTION</h2>
<p>Set the default keyring to which implicitly requested keys will be linked for this thread, and return the previous setting. Implicit key requests are those made by internal kernel components, such as can occur when, for example, opening files on an AFS or NFS filesystem. Setting the default keyring also has an effect when requesting a key from user space; see <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2) for details.</p>
<p>The <i>op</i> argument should contain one of the following values, to specify the new default keyring:</p>
<dl> 
<dt><b>KEY_REQKEY_DEFL_NO_CHANGE</b></dt> 
<dd>Don't change the default keyring. This can be used to discover the current default keyring (without changing it).</dd> 
<dt><b>KEY_REQKEY_DEFL_DEFAULT</b></dt> 
<dd>This selects the default behavior, which is to use the thread-specific keyring if there is one, otherwise the process-specific keyring if there is one, otherwise the session keyring if there is one, otherwise the UID-specific session keyring, otherwise the user-specific keyring.</dd> 
<dt><b>KEY_REQKEY_DEFL_THREAD_KEYRING</b></dt> 
<dd>Use the thread-specific keyring (<b><a href="/docs/linux/man/7-thread-keyring/">thread-keyring</a></b>(7)) as the new default keyring.</dd> 
<dt><b>KEY_REQKEY_DEFL_PROCESS_KEYRING</b></dt> 
<dd>Use the process-specific keyring (<b><a href="/docs/linux/man/7-process-keyring/">process-keyring</a></b>(7)) as the new default keyring.</dd> 
<dt><b>KEY_REQKEY_DEFL_SESSION_KEYRING</b></dt> 
<dd>Use the session-specific keyring (<b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7)) as the new default keyring.</dd> 
<dt><b>KEY_REQKEY_DEFL_USER_KEYRING</b></dt> 
<dd>Use the UID-specific keyring (<b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7)) as the new default keyring.</dd> 
<dt><b>KEY_REQKEY_DEFL_USER_SESSION_KEYRING</b></dt> 
<dd>Use the UID-specific session keyring (<b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7)) as the new default keyring.</dd> 
<dt><b>KEY_REQKEY_DEFL_REQUESTOR_KEYRING</b> (since Linux 2.6.29)</dt> 
<dd>Use the requestor keyring.</dd>
</dl>
<p>All other values are invalid.</p>
<p>The setting controlled by this operation is inherited by the child of <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, the ID of the previous default keyring to which implicitly requested keys were linked (one of <b>KEY_REQKEY_DEFL_USER_*</b>).</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_set_reqkey_keyring/">keyctl_set_reqkey_keyring</a></b>(3)</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.13.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_set_reqkey_keyring/">keyctl_set_reqkey_keyring</a></b>(3)</p>
