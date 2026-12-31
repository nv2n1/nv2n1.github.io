---

title: "keyctl_chown(3)"
name: "keyctl_chown"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_chown/"
description: "keyctl_chown – change the ownership of a key"
---

<p>keyctl_chown – change the ownership of a key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_chown(key_serial_t key, uid_t uid, gid_t gid);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_chown</b>() changes the user and group ownership details of a key.</p>
<p>A setting of <b>-1</b> on either <i>uid</i> or <i>gid</i> will cause that setting to be ignored.</p>
<p>A process that does not have the <b>SysAdmin</b> capability may not change a key's UID or set the key's GID to a value that does not match the process's GID or one of its group list.</p>
<p>The caller must have <b>setattr</b> permission on a key to be able to change its ownership.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_chown</b>() returns <b>0 .</b> On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The specified key does not exist.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The specified key has expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The specified key has been revoked.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>Changing the UID to the one specified would run that UID out of quota.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The key exists, but does not grant <b>setattr</b> permission to the calling process.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
