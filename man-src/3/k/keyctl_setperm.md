---

title: "keyctl_setperm(3)"
name: "keyctl_setperm"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_setperm/"
description: "keyctl_setperm – change the permissions mask on a key"
---

<p>keyctl_setperm – change the permissions mask on a key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_setperm(key_serial_t key, key_perm_t perm);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_setperm</b>() changes the permissions mask on a key.</p>
<p>A process that does not have the <b>SysAdmin</b> capability may not change the permissions mask on a key that doesn't have the same UID as the caller.</p>
<p>The caller must have <b>setattr</b> permission on a key to be able to change its permissions mask.</p>
<p>The permissions mask is a bitwise-OR of the following flags:</p>
<dl> 
<dt><b>KEY_xxx_VIEW</b></dt> 
<dd>Grant permission to view the attributes of a key.</dd> 
<dt><b>KEY_xxx_READ</b></dt> 
<dd>Grant permission to read the payload of a key or to list a keyring.</dd> 
<dt><b>KEY_xxx_WRITE</b></dt> 
<dd>Grant permission to modify the payload of a key or to add or remove links to/from a keyring.</dd> 
<dt><b>KEY_xxx_SEARCH</b></dt> 
<dd>Grant permission to find a key or to search a keyring.</dd> 
<dt><b>KEY_xxx_LINK</b></dt> 
<dd>Grant permission to make links to a key.</dd> 
<dt><b>KEY_xxx_SETATTR</b></dt> 
<dd>Grant permission to change the ownership and permissions attributes of a key.</dd> 
<dt><b>KEY_xxx_ALL</b></dt> 
<dd>Grant all the above.</dd>
</dl>
<p>The '<b>xxx</b>' in the above should be replaced by one of:</p>
<dl> 
<dt><b>POS</b></dt> 
<dd>Grant the permission to a process that possesses the key (has it attached searchably to one of the process's keyrings).</dd> 
<dt><b>USR</b></dt> 
<dd>Grant the permission to a process with the same UID as the key.</dd> 
<dt><b>GRP</b></dt> 
<dd>Grant the permission to a process with the same GID as the key, or with a match for the key's GID amongst that process's Groups list.</dd> 
<dt><b>OTH</b></dt> 
<dd>Grant the permission to any other process.</dd>
</dl>
<p>Examples include: <b>KEY_POS_VIEW</b>, <b>KEY_USR_READ</b>, <b>KEY_GRP_SEARCH</b> and <b>KEY_OTH_ALL</b>.</p>
<p>User, group and other grants are exclusive: if a process qualifies in the 'user' category, it will not qualify in the 'groups' category; and if a process qualifies in either 'user' or 'groups' then it will not qualify in the 'other' category.</p>
<p>Possessor grants are cumulative with the grants from the 'user', 'groups' and 'other' categories.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_setperm</b>() returns <b>0 .</b> On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The specified key does not exist.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The specified key has expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The specified key has been revoked.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The named key exists, but does not grant <b>setattr</b> permission to the calling process.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
