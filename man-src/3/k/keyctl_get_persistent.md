---

title: "keyctl_get_persistent(3)"
name: "keyctl_get_persistent"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_get_persistent/"
description: "keyctl_get_persistent – get the persistent keyring for a user"
---

<p>keyctl_get_persistent – get the persistent keyring for a user</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_get_persistent(uid_t uid, key_serial_t keyring);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_get_persistent</b>() gets the persistent keyring for the specified user ID. Unlike the session and user keyrings, this keyring will persist once all login sessions have been deleted and can thus be used to carry authentication tokens for processes that run without user interaction, such as programs started by cron.</p>
<p>The persistent keyring will be created by the kernel if it does not yet exist. Each time this function is called, the persistent keyring will have its expiration timeout reset to the value in:</p>
<dl> 
 
<dd>/proc/sys/kernel/keys/persistent_keyring_expiry</dd>
</dl>
<p>(by default three days). Should the timeout be reached, the persistent keyring will be removed and everything it pins can then be garbage collected.</p>
<p>If <i>uid</i> is <b>-1</b> then the calling process's real user ID will be used. If <i>uid</i> is not <b>-1</b> then error <b>EPERM</b> will be given if the user ID requested does not match either the caller's real or effective user IDs or if the calling process does not have <b>SetUid</b> capability.</p>
<p>If successful, a link to the persistent keyring will be added into <i>keyring</i>.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_get_persistent</b>() returns the serial number of the persistent keyring. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>Not permitted to access the persistent keyring for the requested <i>uid</i>.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to create the persistent keyring or to extend <i>keyring</i>.</dd> 
<dt><b>ENOKEY</b></dt> 
<dd><i>keyring</i> does not exist.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd><i>keyring</i> has expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd><i>keyring</i> has been revoked.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The user does not have sufficient quota to extend <i>keyring</i>.</dd> 
<dt><b>EACCES</b></dt> 
<dd><i>keyring</i> exists, but does not grant <b>write</b> permission to the calling process.  </dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7), <b><a href="/docs/linux/man/7-persistent-keyring/">persistent-keyring</a></b>(7),</p>
