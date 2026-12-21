---
title: "KEYCTL_GET_KEYRING_ID(2)"
name: "keyctl_get_keyring_id"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_get_keyring_id/"
description: "KEYCTL_GET_KEYRING_ID – map a special key ID to a real key ID for this process"
---

<p>KEYCTL_GET_KEYRING_ID – map a special key ID to a real key ID for this process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_GET_KEYRING_ID, key_serial_t key,
             int arg3);</code></pre><h2>DESCRIPTION</h2>
<p>Map a special key ID to a real key ID for this process.</p>
<p>This operation looks up the special key whose ID is provided in <i>key</i>. If the special key is found, the ID of the corresponding real key is returned as the function result. The following values may be specified in <i>key</i>:</p>
<dl> 
<dt><b>KEY_SPEC_THREAD_KEYRING</b></dt> 
<dd>This specifies the calling thread's thread-specific keyring. See <b><a href="/docs/linux/man/7-thread-keyring/">thread-keyring</a></b>(7).</dd> 
<dt><b>KEY_SPEC_PROCESS_KEYRING</b></dt> 
<dd>This specifies the caller's process-specific keyring. See <b><a href="/docs/linux/man/7-process-keyring/">process-keyring</a></b>(7).</dd> 
<dt><b>KEY_SPEC_SESSION_KEYRING</b></dt> 
<dd>This specifies the caller's session-specific keyring. See <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7).</dd> 
<dt><b>KEY_SPEC_USER_KEYRING</b></dt> 
<dd>This specifies the caller's UID-specific keyring. See <b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7).</dd> 
<dt><b>KEY_SPEC_USER_SESSION_KEYRING</b></dt> 
<dd>This specifies the caller's UID-session keyring. See <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7).</dd> 
<dt><b>KEY_SPEC_REQKEY_AUTH_KEY</b> (since Linux 2.6.16)</dt> 
<dd>This specifies the authorization key created by <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2) and passed to the process it spawns to generate a key. This key is available only in a <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8)-style program that was passed an authorization key by the kernel and ceases to be available once the requested key has been instantiated; see <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2).</dd> 
<dt><b>KEY_SPEC_REQUESTOR_KEYRING</b> (since Linux 2.6.29)</dt> 
<dd>This specifies the key ID for the <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2) destination keyring. This keyring is available only in a <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8)-style program that was passed an authorization key by the kernel and ceases to be available once the requested key has been instantiated; see <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2).</dd>
</dl>
<p>The behavior if the key specified in <i>key</i> does not exist depends on the value of <i>arg3</i>. If <i>arg3</i> contains a nonzero value, then —if it is appropriate to do so (e.g., when looking up the user, user-session, or session key)— a new key is created and its real key ID returned as the function result. Otherwise, the operation fails with the error <b>ENOKEY</b>.</p>
<p>If a valid key ID is specified in <i>key</i>, and the key exists, then this operation simply returns the key ID. If the key does not exist, the call fails with error <b>ENOKEY</b>.</p>
<p>The caller must have <i>search</i> permission on a keyring in order for it to be found.</p> <h2>RETURN VALUE</h2>
<p>On success, the ID of the requested keyring.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The key specified in <i>key</i> did not exist, and <i>arg3</i> was zero (meaning don't create the key if it didn't exist).</dd>
</dl> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_get_keyring_id/">keyctl_get_keyring_ID</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_get_keyring_id/">keyctl_get_keyring_ID</a></b>(3)</p>
