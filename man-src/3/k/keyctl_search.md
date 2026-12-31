---

title: "keyctl_search(3)"
name: "keyctl_search"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_search/"
description: "keyctl_search – search a keyring for a key"
---

<p>keyctl_search – search a keyring for a key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_search(key_serial_t keyring, const char *type,
const char *description, key_serial_t destination);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_search</b>() recursively searches the <i>keyring</i> for a key of the specified <i>type</i> and <i>description</i>.</p>
<p>If found, the key will be attached to the <i>destination</i> keyring (if given), and its serial number will be returned.</p>
<p>The source keyring must grant <b>search</b> permission to the caller, and for a key to be found, it must also grant <b>search</b> permission to the caller. Child keyrings will be only be recursively searched if they grant <b>search</b> permission to the caller as well.</p>
<p>If the destination keyring is <b>zero</b>, no attempt will be made to forge a link to the key, and just the serial number will be returned.</p>
<p>If the destination keyring is given, then the link may only be formed if the found key grants the caller <b>link</b> permission and the destination keyring grants the caller <b>write</b> permission.</p>
<p>If the search is successful, and if the destination keyring already contains a link to a key that matches the specified <i>type</i> and <i>description</i>, then that link will be replaced by a link to the found key.</p>
<p>The source keyring and destination keyring serial numbers may be those of valid keyrings to which the caller has appropriate permission, or they may be special keyring IDs:</p>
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
</dl> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_search</b>() returns the serial number of the key it found. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>One of the keyrings doesn't exist, no key was found by the search, or the only key found by the search was a negative key.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>One of the keyrings is a valid key that isn't a keyring.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>One of the keyrings has expired, or the only key found was expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>One of the keyrings has been revoked, or the only key found was revoked.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to expand the destination keyring.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The key quota for this user would be exceeded by creating a link to the found key in the destination keyring.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The source keyring didn't grant <b>search</b> permission, the destination keyring didn't grant <b>write</b> permission or the found key didn't grant <b>link</b> permission to the caller.</dd>
</dl> <h2>LINKING</h2>
<p>Although this is a Linux system call, it is not present in <i>libc</i> but can be found rather in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
